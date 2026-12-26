# dsa-java-articles — notes for future sessions

Udhayakumar's copy of `manoshrinivasnm-glitch/dsa-java-articles` (Jekyll site, 583 Striver A2Z/SDE/Blind-75 articles
with Java solutions). Hosted at https://udhayakumar-gj.github.io/dsa_problem/ once pushed; `origin` is
`udhayakumar-Gj/dsa_problem` (the local folder is still named dsa-java-articles), `upstream` is the original (merge from it with `git fetch upstream && git merge upstream/main`).

## What this fork adds (see README for the user-facing version)

- **Problem link column** on every table (after Sheets). Source of truth is each article's front matter:
  `leetcode:` (+ `leetcode_premium: true` when LeetCode locks it), `gfg:` (`/problems/<slug>/1` practice URL),
  `practice:` + `practice_site:` for any other judge (TUF+ `takeuforward.org/practice/dsa/<slug>`, Code360).
  Preference order LeetCode → GFG → other; both are shown when both are set. 26 pure-theory rows have none ("—").
- **Solved status is static**: `_data/solved.json` (`ids` = union, `sources.{tuf,leetcode,gfg,manual}` = who reported
  what, each with `label`, `synced`, `ids`) is written by `tools/sync_solved.py` and rendered by `build_site.py`
  (row class `done`, Solved column with a per-judge tooltip, counts, `done` flag in `search-index.json`,
  "✓ Solved" pill via `site.data.solved.ids contains page.id`). The user explicitly did NOT want browser-memory
  (localStorage) tracking; `assets/progress.js` only does 🎲 Random (unsolved) / 🔁 Revise (random solved) and the
  hide-solved toggle.
- **Where the solved lists come from** (all verified 2026-12-26):
  - takeUforward: logged-in `/prep-hub/<sheet>?page=sheet` pages embed `"solvedProblemIds":[...]`; ids equal
    article ids. Sessions expire after about 30 days (page redirects to `/session-recovery`).
  - LeetCode: `https://leetcode.com/api/problems/all/` returns `status: "ac"` per problem for the logged-in user
    (`user_name` is empty when logged out). There is no public full list, only counts and the last 20 accepted.
  - GeeksforGeeks: public, no login: `POST practiceapi.geeksforgeeks.org/api/v1/user/problems/submissions/` with
    `{"handle": ...}` returns every solved problem with its slug.
  - To refresh with Claude: read TUF and LeetCode through Claude in Chrome (the user's logged-in profile; the tool
    truncates strings at 1,000 chars and arrays at 100 items, so return slugs in chunks), GFG with curl, feed
    `sync_solved.py --tuf-json/--leetcode-json/--gfg-handle`, then commit and push.
  - GFG problems solved under a slug the sheet does not link (rows that link LeetCode instead) are not counted.
- A web page cannot open a link in a background tab (Chrome forces a foreground tab for synthesized clicks); only
  the user's Cmd-click or a browser extension can. An optional unpacked extension for this site sits in
  `tools/background-tab-extension/` on the user's Mac, untracked until they decide whether to keep it.
- `tools/check_links.py` live-checks every link (LeetCode GraphQL + GFG page titles; GFG returns 200 for bad slugs).

## Workflow

```
python3 tools/build_site.py      # regenerates index.md, all.md, topics/*.md, search-index.json, prev/next
python3 tools/validate.py        # structure + link-shape checks (0 issues expected)
python3 tools/check_links.py     # slow, hits the network; run after editing links
```

Local preview: Homebrew Ruby 4 + gems were installed for this; the binary is
`/opt/homebrew/lib/ruby/gems/4.0.0/bin/jekyll` (not on PATH). `jekyll serve --baseurl /dsa_problem` from the
repo root, then open http://localhost:4000/dsa_problem/. `_site/` is git-ignored.

GitHub Pages: branch `main`, folder `/ (root)`. `_config.yml` `url`/`baseurl`/`repo_url` are already set for this account.
