#!/usr/bin/env python3
"""Sync solved marks into _data/solved.json from the judges you solve on, then rebuild the index pages.

Three sources. Each run replaces only the lists of the sources you pass; a problem shows as solved when ANY
source has it. The result is static and committed: nothing is kept in the browser.

  takeUforward   Problem ids on TUF's prep-hub sheets are this repo's p/<id>.md ids. A logged-in sheet page
                 (https://takeuforward.org/prep-hub/<sheet>?page=sheet) embeds "solvedProblemIds":[...].
  LeetCode       https://leetcode.com/api/problems/all/ lists every problem with "status": "ac" for the
                 logged-in user. Solved slugs are matched against each article's `leetcode:` link.
  GeeksforGeeks  A profile's solved list is public, no login: POST
                 practiceapi.geeksforgeeks.org/api/v1/user/problems/submissions/ with {"handle": ...}.
                 Solved slugs are matched against each article's `gfg:` link.

Usage (flags can be combined in one run):
  tools/sync_solved.py --gfg-handle <your GFG handle>
  tools/sync_solved.py --leetcode-json lc.json      # see below
  tools/sync_solved.py --tuf-json tuf.json          # see below
  tools/sync_solved.py --tuf-cookie "<Cookie header of a logged-in takeuforward.org request>"
  tools/sync_solved.py --ids 38,43                  # manual marks (their own source)
  tools/sync_solved.py --unsolve 38
  tools/sync_solved.py --clear leetcode             # forget one source: tuf | leetcode | gfg | manual | all
  tools/sync_solved.py --show
  Add --dry-run to print what would change without writing anything.

Getting lc.json: while logged in to LeetCode, open https://leetcode.com/api/problems/all/ in the browser and
save the page as lc.json. The raw response is accepted as is; a JSON list of solved slugs works too.

Getting tuf.json: in a logged-in takeuforward.org tab, run this in the DevTools console and save the printed JSON:
  (async()=>{const o={};for(const s of ['strivers-a2z-dsa-sheet','strivers-sde-sheet','blind-75']){const h=await fetch(
  '/prep-hub/'+s+'?page=sheet',{credentials:'include'}).then(r=>r.text());const m=h.replace(/\\"/g,'"').match(
  /"solvedProblemIds":\[([^\]]*)\]/);o[s]=m?m[1].split(',').filter(Boolean).map(Number):[]}console.log(JSON.stringify(o))})()

Everything except --show / --dry-run rewrites _data/solved.json and runs tools/build_site.py. Commit and push after."""
import argparse, collections, datetime, glob, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_data', 'solved.json')
KNOWN = {p['id']: p['title'] for p in json.load(open(os.path.join(ROOT, '_data', 'problems.json'), encoding='utf-8'))}
LABELS = collections.OrderedDict([('tuf', 'takeUforward'), ('leetcode', 'LeetCode'), ('gfg', 'GeeksforGeeks'), ('manual', 'Manual')])

TUF_SHEETS = ['strivers-a2z-dsa-sheet', 'strivers-sde-sheet', 'blind-75']
TUF_SHEET_URL = 'https://takeuforward.org/prep-hub/{sheet}?page=sheet'
TUF_SOLVED_RE = re.compile(r'"solvedProblemIds":\[([^\]]*)\]')
GFG_API = 'https://practiceapi.geeksforgeeks.org/api/v1/user/problems/submissions/'
LINK_RE = {'leetcode': re.compile(r'^leetcode:\s*https://leetcode\.com/problems/([a-z0-9-]+)/', re.M),
           'gfg': re.compile(r'^gfg:\s*https://www\.geeksforgeeks\.org/problems/([a-z0-9-]+)/', re.M)}
UA = {'User-Agent': 'Mozilla/5.0'}


# ---------------------------------------------------------------- state
def load():
    doc = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    if 'sources' not in doc:                        # file written before sources existed: it was TUF only
        old = [int(i) for i in doc.get('ids', [])]
        doc['sources'] = {'tuf': {'label': LABELS['tuf'], 'synced': doc.get('synced'), 'ids': old}} if old else {}
    return doc


def union(sources):
    return sorted({int(i) for s in sources.values() for i in s.get('ids', [])})


def link_index():
    """slug -> [article ids], per judge, from the articles' front matter."""
    idx = {k: collections.defaultdict(list) for k in LINK_RE}
    for path in glob.glob(os.path.join(ROOT, 'p', '*.md')):
        name = os.path.basename(path)[:-3]
        if not name.isdigit():
            continue
        fm = open(path, encoding='utf-8').read().split('\n---\n', 1)[0]
        for judge, rx in LINK_RE.items():
            m = rx.search(fm)
            if m:
                idx[judge][m.group(1)].append(int(name))
    return idx


# ---------------------------------------------------------------- readers: each returns a set of article ids
def tuf_from_obj(obj, found=None):
    """Walk any JSON shape and collect ids: plain lists of ids, or entries flagged solved."""
    if found is None:
        found = set()
    if isinstance(obj, list):
        if obj and all(isinstance(x, (int, str)) and str(x).isdigit() for x in obj):
            found.update(int(x) for x in obj)
        else:
            for x in obj:
                tuf_from_obj(x, found)
    elif isinstance(obj, dict):
        pid = next((int(obj[k]) for k in ('id', 'problem_id', 'problemId') if str(obj.get(k, '')).isdigit()), None)
        flag = obj.get('solved', obj.get('is_solved', obj.get('completed')))
        if pid is not None and flag is True:
            found.add(pid)
        for v in obj.values():
            if isinstance(v, (dict, list)):
                tuf_from_obj(v, found)
    return found


def tuf_from_cookie(cookie):
    found = set()
    for sheet in TUF_SHEETS:
        req = urllib.request.Request(TUF_SHEET_URL.format(sheet=sheet), headers=dict(UA, Cookie=cookie, Accept='text/html'))
        html = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')
        m = TUF_SOLVED_RE.search(html.replace('\\"', '"'))
        if not m:
            sys.exit(f'takeUforward: no solvedProblemIds on the {sheet} page (cookie expired or not logged in)')
        ids = {int(x) for x in m.group(1).split(',') if x.strip().isdigit()}
        print(f'  takeUforward {sheet}: {len(ids)} solved')
        found |= ids
    return found


def leetcode_slugs(path):
    d = json.load(open(path, encoding='utf-8'))
    if isinstance(d, dict) and 'stat_status_pairs' in d:            # raw /api/problems/all/ response
        if not d.get('user_name'):
            sys.exit('LeetCode: that file was saved while logged out (no user_name, every status is null)')
        return [p['stat']['question__title_slug'] for p in d['stat_status_pairs'] if p.get('status') == 'ac']
    if isinstance(d, dict):
        d = d.get('leetcode', d.get('slugs', []))
    if not isinstance(d, list) or not all(isinstance(x, str) for x in d):
        sys.exit('LeetCode: expected the /api/problems/all/ response or a JSON list of slugs')
    return d


def gfg_slugs(handle=None, path=None):
    if path:
        d = json.load(open(path, encoding='utf-8'))
    else:
        body = json.dumps({'handle': handle, 'requestType': '', 'year': '', 'month': ''}).encode()
        req = urllib.request.Request(GFG_API, data=body, headers=dict(UA, **{
            'Content-Type': 'application/json', 'Origin': 'https://www.geeksforgeeks.org', 'Referer': 'https://www.geeksforgeeks.org/'}))
        d = json.load(urllib.request.urlopen(req, timeout=60))
        if d.get('status') != 'success':
            sys.exit(f'GeeksforGeeks: {d.get("message") or d}')
    if isinstance(d, list):
        return {s: s for s in d}
    out = {}
    for level in (d.get('result') or {}).values():                  # {"Easy": {"<pid>": {"slug", "pname", ...}}, ...}
        for v in (level or {}).values():
            out[v['slug']] = v.get('pname', v['slug'])
    return out


def match(judge, slugs, names=None):
    idx = link_index()[judge]
    ids = {i for s in slugs for i in idx.get(s, [])}
    hit = [s for s in slugs if s in idx]
    miss = [s for s in slugs if s not in idx]
    print(f'  {LABELS[judge]}: {len(slugs)} solved on the account, {len(hit)} of them are linked from the sheet -> {len(ids)} rows')
    if miss and names:
        shown = ', '.join(names.get(s, s) for s in miss[:12])
        print(f'    solved but not linked from any row ({len(miss)}): {shown}{" ..." if len(miss) > 12 else ""}')
    return ids


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--tuf-json'); ap.add_argument('--tuf-cookie')
    ap.add_argument('--leetcode-json')
    ap.add_argument('--gfg-handle'); ap.add_argument('--gfg-json')
    ap.add_argument('--ids', help='comma-separated article ids to mark solved by hand')
    ap.add_argument('--unsolve', help='comma-separated article ids to remove from the manual marks')
    ap.add_argument('--clear', choices=list(LABELS) + ['all'])
    ap.add_argument('--show', action='store_true'); ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    doc = load()
    sources = doc['sources']
    before = set(union(sources))
    today = datetime.date.today().isoformat()
    changed = False

    def put(name, ids):
        nonlocal changed
        unknown = sorted(i for i in ids if i not in KNOWN)
        if unknown:
            print(f'    {len(unknown)} ids are not in this repo and were ignored: {unknown[:10]}{"..." if len(unknown) > 10 else ""}')
        sources[name] = {'label': LABELS[name], 'synced': today, 'ids': sorted(i for i in ids if i in KNOWN)}
        changed = True

    if a.clear:
        for name in (list(sources) if a.clear == 'all' else [a.clear]):
            sources.pop(name, None)
        changed = True
    if a.tuf_cookie:
        put('tuf', tuf_from_cookie(a.tuf_cookie))
    if a.tuf_json:
        ids = tuf_from_obj(json.load(open(a.tuf_json, encoding='utf-8')))
        print(f'  takeUforward: {len(ids)} solved ids in {os.path.basename(a.tuf_json)}')
        put('tuf', ids)
    if a.leetcode_json:
        put('leetcode', match('leetcode', leetcode_slugs(a.leetcode_json)))
    if a.gfg_handle or a.gfg_json:
        names = gfg_slugs(a.gfg_handle, a.gfg_json)
        put('gfg', match('gfg', list(names), names))
    if a.ids or a.unsolve:
        manual = set(sources.get('manual', {}).get('ids', []))
        manual |= {int(x) for x in re.split(r'[,\s]+', (a.ids or '').strip()) if x}
        gone = {int(x) for x in re.split(r'[,\s]+', (a.unsolve or '').strip()) if x}
        manual -= gone
        put('manual', manual)
        for i in sorted(gone):
            held = [LABELS.get(k, k) for k, s in sources.items() if i in s.get('ids', [])]
            if held:
                print(f'    {i} stays solved: {", ".join(held)} still reports it')

    # keep a stable order and drop empty sources
    doc['sources'] = collections.OrderedDict((k, sources[k]) for k in LABELS if sources.get(k, {}).get('ids'))
    after = set(union(doc['sources']))

    if a.show or not changed:
        print(f'{len(after)} of {len(KNOWN)} solved (last synced {doc.get("synced")})')
        for k, s in doc['sources'].items():
            print(f'  {s["label"]:14} {len(s["ids"]):4} rows   synced {s.get("synced")}')
        return
    print(f'solved: {len(before)} -> {len(after)} of {len(KNOWN)}   (+{len(after - before)} / -{len(before - after)})')
    for i in sorted(before - after):
        print(f'    no longer solved: {i} {KNOWN.get(i, "?")}')
    if a.dry_run:
        print('dry run: nothing written'); return
    doc.pop('source', None)
    out = collections.OrderedDict([('synced', today), ('ids', sorted(after)), ('sources', doc['sources'])])
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1)
        f.write('\n')
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'build_site.py')], check=True)


if __name__ == '__main__':
    main()
