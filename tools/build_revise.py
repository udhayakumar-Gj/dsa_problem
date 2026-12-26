#!/usr/bin/env python3
"""Generate the pattern-first revision guides under revise/ from GUIDES below.

A revise guide is the quick-glance layer that sits on top of the per-problem articles: the sheet grouped by the
TECHNIQUE you reach for, with a template and a one-line trigger per problem, each linking to its full article.
One entry per topic here; the plan is to build every topic, then a merged index. Run after editing GUIDES:
    python3 tools/build_revise.py
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROB = {p['id']: p for p in json.load(open(os.path.join(ROOT, '_data', 'problems.json'), encoding='utf-8'))}
_solved = json.load(open(os.path.join(ROOT, '_data', 'solved.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, '_data', 'solved.json')) else {'ids': [], 'sources': {}}
SOLVED_ON = {}
for _k, _s in _solved.get('sources', {}).items():
    for _i in _s.get('ids', []):
        SOLVED_ON.setdefault(int(_i), []).append(_s.get('label', _k))
SOLVED = set(int(i) for i in _solved.get('ids', [])) | set(SOLVED_ON)

def T(id):   # template line helper for templates written in the sections
    return id

# Each section: (title, tag, key_html, [(problem_id, cue), ...])
# key_html may contain a <pre> template. Fundamentals ids (theory) are listed in `fundamentals`.
TREES = {
    'slug': 'trees',
    'title': 'Binary Trees + BST',
    'blurb': ('Grouped by the technique you reach for, not by difficulty. Two ideas carry almost all of it. '
              '(1) Every tree problem is one recursion where you choose <b>what to return to the parent</b> and '
              '<b>when you touch the node</b> (pre / in / post). (2) A BST adds two superpowers: '
              '<b>compare and walk one side</b>, and <b>inorder is sorted</b>. Each card has the template and a '
              'one-line trigger; click a problem for the full walkthrough.'),
    'fundamentals': [2865, 2864, 1153, 111],
    'tips': [
        'Pick the traversal from the data flow: need results from the children first? <b>postorder</b> '
        '(bottom-up). Passing context down, like a valid range or a path? <b>preorder</b> (top-down).',
        'Before coding, write two lines: what <code>f(node)</code> <b>returns</b>, and what the <b>null base '
        'case</b> returns. Everything else follows.',
        'Keep the answer in <b>one global</b> and return the recurrence value to the parent. Don\'t force both '
        'into the return type; use a field or a tiny holder class.',
        'BST? Always ask \u201ccan I use the order?\u201d \u2014 compare to walk <b>one</b> side (O(h)), or do '
        'an <b>inorder</b> to get a sorted stream.',
        'Position matters (views, width, vertical, zig-zag) \u2192 <b>BFS with a queue</b> carrying a horizontal '
        'distance, level, or index.',
        'Dry-run a 3-node tree through the base case and the combine step before you trust the recursion.',
    ],
    'pitfalls': [
        'Forgetting the <code>null</code> base case \u2192 NullPointerException. Decide its value up front '
        '(0 for height, a neutral true/0 for checks).',
        'Height off-by-one: fix a <b>nodes-vs-edges</b> convention once and keep it. <b>Diameter</b> counts edges, '
        'so it is <code>L + R</code>, not <code>L + R + 1</code>.',
        'Max path sum: clamp negative children with <code>max(0, child)</code>; the value that <b>turns</b> at a '
        'node <code>node+L+R</code> updates the answer but you <b>return</b> <code>node+max(L,R)</code>.',
        'Diameter / balanced by calling <code>height()</code> at every node is O(n\u00b2). Compute height <b>once</b> '
        'bottom-up and update the answer inside that same pass.',
        'Validate BST: comparing only parent vs child is wrong. Carry a <code>(low, high)</code> range down '
        '(use <code>long</code> bounds for MIN/MAX values), or track the inorder <b>prev</b>. Mind strict <code>&lt;</code>.',
        'BST delete with two children: replace the node with its <b>inorder successor</b> (leftmost of the right '
        'subtree), then delete that successor.',
        'Build from traversals: index the inorder with a <b>HashMap</b> or it becomes O(n\u00b2); pass the exact '
        'subarray bounds to each side.',
        'Morris traversal: <b>restore the thread</b> (<code>right = null</code>) after using it, or you corrupt the '
        'tree and loop forever.',
        'Serialize must record the <b>nulls</b> or the shape is ambiguous; deserialize by reading tokens in the '
        'same order you wrote them.',
    ],
    'sections': [
        ('Traversals — the four orders', 'the alphabet',
         '<p>Order = when you visit the node relative to its children. Recursive is the default; know the '
         'iterative stack versions and the O(1)-space Morris for interviews.</p>'
         '<pre><code>pre(n):  visit(n); pre(L); pre(R)\nin(n):   in(L);  visit(n); in(R)   // BST: gives sorted order\n'
         'post(n): post(L); post(R); visit(n)\nlevel:   queue; pop, visit, push L then R   // BFS, one list per level</code></pre>',
         [(134, 'BFS with a queue, one list per level'),
          (137, 'recursive node → left → right'),
          (2785, 'recursive left → node → right'),
          (135, 'recursive left → right → node'),
          (136, 'all three orders filled in a single recursion'),
          (2872, 'iterative preorder: stack, push right then left'),
          (2786, 'iterative inorder: go left pushing, pop + visit, go right'),
          (2787, 'iterative postorder with one stack + last-visited pointer'),
          (2788, 'iterative postorder with two stacks (reverse of modified preorder)'),
          (2791, 'Morris preorder: O(1) space, thread the predecessor'),
          (2792, 'Morris inorder: O(1) space, visit when you unthread')]),

        ('Bottom-up postorder — the "height" family', 'the #1 pattern',
         '<p>The single highest-value tree template. The function returns a value up to the parent while a global '
         'tracks the answer. Learn it once and six problems fall out.</p>'
         '<pre><code>int f(node):\n  if node == null: return 0\n  L = f(node.left); R = f(node.right)\n'
         '  ans = combine(ans, L, R, node)   // update the global here\n  return 1 + max(L, R)             // hand the parent your height</code></pre>',
         [(131, 'return 1 + max(L, R)'),
          (130, 'diameter: ans = max(ans, L + R); return height'),
          (127, 'balanced: if |L − R| > 1 flag false; return height'),
          (132, 'max path sum: L=max(0,L), R=max(0,R); ans=max(ans, node+L+R); return node+max(L,R)'),
          (185, 'children-sum: verify node.val == L + R bottom-up'),
          (117, 'count nodes in a complete tree: equal left/right height → 2^h−1, else recurse')]),

        ('Path & ancestor — carry a path, or a parent map', 'top-down / LCA',
         '<p>Either push the node onto a path and backtrack on the way up, or build parent pointers with one BFS '
         'and then BFS outward. LCA is the odd one: it bubbles up the first node where the two targets split.</p>'
         '<pre><code>LCA(node, p, q):\n  if node == null or node == p or node == q: return node\n'
         '  l = LCA(left); r = LCA(right)\n  if l and r: return node   // split point\n  return l != null ? l : r</code></pre>',
         [(122, 'root-to-leaf: add node to path, recurse, remove on return'),
          (118, 'LCA in a tree: the node where p and q come from different sides'),
          (121, 'nodes at distance K: parent map (BFS), then BFS K levels from the target'),
          (120, 'burn the tree: same parent-map BFS, count levels to the farthest node')]),

        ('Compare two trees — recurse both in lockstep', 'two-pointer on trees',
         '<p>Walk both trees at once. Both null is fine, exactly one null fails, otherwise values match and the '
         'children match — mirrored for symmetry.</p>'
         '<pre><code>same(a, b):  a==null && b==null -> true;  a==null || b==null -> false\n'
         '             a.val==b.val && same(a.L,b.L) && same(a.R,b.R)\nsymmetric:   mirror(a.L,b.R) && mirror(a.R,b.L)</code></pre>',
         [(129, 'identical: value equal and both subtrees same'),
          (2784, 'symmetric: compare left-subtree against mirrored right-subtree'),
          (2408, 'subtree: run same() at every node (or serialize + substring)')]),

        ('Views & level-order with position', 'BFS + a coordinate',
         '<p>Level-order BFS carrying a horizontal distance (hd) or a level index. First or last node per level, '
         'or per hd, gives the view.</p>'
         '<pre><code>queue of (node, hd); for top/bottom keep a map hd -> node\n'
         'top view  = first node seen at each hd\nbottom view = last node seen at each hd</code></pre>',
         [(2782, 'left / right view: first / last node of each level'),
          (124, 'top view: first node seen per horizontal distance'),
          (115, 'bottom view: last node seen per horizontal distance'),
          (125, 'vertical order: map hd → level → nodes, output sorted'),
          (126, 'zig-zag: level-order, flip direction each level'),
          (116, 'boundary: left edge + leaves + reversed right edge'),
          (119, 'max width: number nodes 2i / 2i+1, width = last − first + 1')]),

        ('Build / construct', 'root then split',
         '<p>A traversal array names the root; the inorder index tells you how many nodes go left vs right; recurse '
         'on the two slices.</p>'
         '<pre><code>pre[0]  = root  (preorder + inorder)\npost[last] = root  (postorder + inorder)\n'
         'find root in inorder -> left size -> recurse both halves</code></pre>',
         [(110, 'from preorder + inorder: pre[0] is the root'),
          (2781, 'from postorder + inorder: post[last] is the root'),
          (2783, 'invert / flip: swap the two children recursively')]),

        ('Restructure pointers in place', 'rewire L / R',
         '<p>Change the tree’s own pointers. Flatten rides a reverse-preorder with a prev pointer; tree-to-DLL '
         'rides an inorder with a prev pointer.</p>'
         '<pre><code>flatten: visit right, then left, then node; node.right = prev; node.left = null; prev = node\n'
         'to DLL : inorder; prev.right = cur; cur.left = prev</code></pre>',
         [(486, 'flatten to a linked list: reverse preorder + prev'),
          (62, 'tree → doubly linked list: inorder + prev linking'),
          (823, 'connect next-right pointers: use the next links already set one level up')]),

        ('Serialize / deserialize', 'tree ↔ string',
         '<p>Preorder with null markers encodes any tree; rebuild by consuming the stream in the same order.</p>'
         '<pre><code>serialize:   preorder, write node.val or "#" for null\ndeserialize: read tokens in order; "#" -> null, else make node and recurse</code></pre>',
         [(112, 'serialize + deserialize with "#" null markers and a queue')]),

        ('BST — search & LCA (walk one side)', 'BST superpower #1',
         '<p>In a BST, compare at the node and go <b>one</b> way, so everything here is O(height). LCA is the split '
         'node: the first place the two values stop agreeing on direction.</p>'
         '<pre><code>search: while node: t==node.val? found; t&lt;node.val? go left : go right\n'
         'LCA   : both &lt; node -> left; both &gt; node -> right; else node is the LCA</code></pre>',
         [(2780, 'search: compare, go left or right'),
          (2398, 'min / max: leftmost / rightmost node'),
          (107, 'floor & ceil: walk down, remember the best candidate'),
          (104, 'insert: walk to the empty spot and attach'),
          (102, 'delete: leaf / one child / two children (swap with inorder successor)'),
          (106, 'LCA in a BST: the split node where p and q diverge'),
          (101, 'construct from preorder: recurse with an (min, max) bound'),
          (2391, 'construct from a sorted array: mid = root, recurse halves (balanced)')]),

        ('BST — kth & validate (inorder is sorted)', 'BST superpower #2',
         '<p>An inorder walk of a BST emits a sorted stream. Track the previous value, count to k, or run two '
         'iterators as a two-pointer.</p>'
         '<pre><code>validate: inorder must be strictly increasing (keep prev)\n'
         'kth     : inorder, stop at the k-th pop   (largest = reverse inorder)</code></pre>',
         [(105, 'kth smallest / largest: inorder and count (largest = reverse inorder)'),
          (100, 'validate: inorder strictly increasing, or carry a (min, max) range'),
          (2775, 'successor / predecessor: walk tracking the last turn, or inorder neighbour'),
          (2774, 'two-sum: forward BST iterator + reverse iterator, two pointers'),
          (97, 'recover two swapped nodes: inorder finds two dips — swap them'),
          (96, 'BST iterator: a controlled stack, next() = next inorder value')]),

        ('BST ↔ tree bridge', 'reuse the postorder template',
         '<p>These treat the BST as a plain tree: the same bottom-up postorder shape from the height family, or two '
         'inorders merged.</p>'
         '<pre><code>largest BST in a tree: postorder returns {min, max, size, isBST}\n'
         'merge two BSTs: inorder each -> merge two sorted lists -> build balanced</code></pre>',
         [(98, 'largest BST in a tree: postorder returning {min, max, size, isBST}'),
          (2772, 'merge two BSTs: two inorders → merge → build balanced')]),
    ],
}

GRAPHS = {
    'slug': 'graphs',
    'title': 'Graphs',
    'blurb': ('Grouped by the technique, following the graph section of your revise doc. Almost everything is '
              '<b>BFS or DFS over an adjacency list with a visited set</b>; the rest is choosing the right '
              'specialised algorithm. Pick the shortest-path algorithm by the <b>weights</b>, reach for <b>DSU</b> '
              'when you keep merging groups, and <b>topological sort</b> when a DAG has ordering or dependencies.'),
    'fundamentals': [1222, 2828, 1221],
    'tips': [
        'Build the <b>adjacency list</b> first (node \u2192 neighbours). Most problems are just a traversal on it.',
        'Always carry a <code>visited[]</code>. In BFS mark a node visited when you <b>enqueue</b> it, not when you '
        'pop it, or it gets queued many times.',
        '<b>BFS</b> for fewest edges / unit weights / multi-source; <b>DFS</b> for components, cycles, topo sort, '
        'and \u201cexplore fully\u201d.',
        'A <b>grid is a graph</b>: a cell\u2019s neighbours are its 4 (or 8) sides \u2014 reuse the same BFS/DFS.',
        'Pick the shortest-path algo by the weights: unit \u2192 <b>BFS</b>; non-negative \u2192 <b>Dijkstra</b>; '
        'negatives or \u201cat most K stops\u201d \u2192 <b>Bellman-Ford</b>; all pairs \u2192 <b>Floyd-Warshall</b>; '
        'DAG \u2192 <b>topo + relax</b>.',
        'Keep merging things and asking \u201csame group?\u201d \u2192 <b>DSU</b>. Ordering/dependencies on a DAG '
        '\u2192 <b>topological sort</b>.',
    ],
    'pitfalls': [
        'No <code>visited[]</code> \u2192 infinite loop on an undirected graph, or endless re-processing.',
        'Undirected cycle: skip the <b>parent</b>, not every visited node \u2014 the edge back to the parent is not '
        'a cycle.',
        'Directed cycle: a plain <code>visited[]</code> is <b>not</b> enough. You need a separate recursion-stack '
        'flag (<code>pathVisited</code>); a node seen in an earlier DFS path is fine.',
        'Dijkstra with <b>negative</b> weights is wrong \u2014 it can finalise a node too early. Use Bellman-Ford.',
        'Dijkstra: when you pop a node, <b>skip it if its distance is stale</b> (<code>d &gt; dist[u]</code>) rather '
        'than keeping a visited[], or you process stale duplicates.',
        'Multi-source BFS: push <b>all</b> sources into the queue before you start, don\'t BFS them one at a time.',
        'Topo sort only exists for a <b>DAG</b>: if Kahn\u2019s processes fewer than V nodes, there is a cycle.',
        'Grid: check row/col bounds <b>before</b> recursing, and mind 4 vs 8 directions \u2014 islands are 4-directional.',
        'DSU without <b>both</b> path compression and union by rank/size degrades to O(n) per operation.',
    ],
    'sections': [
        ('Represent & traverse (BFS / DFS)', 'the alphabet',
         '<p>Store the graph as an adjacency list, then walk it. BFS = queue (shortest in edges); DFS = recursion '
         'or stack (go deep).</p>'
         '<pre><code>BFS: q=[src]; visited[src]=1; while q: u=q.pop(0); for v in adj[u]: if !visited[v]: visited[v]=1; q.add(v)\n'
         'DFS(u): visited[u]=1; for v in adj[u]: if !visited[v]: DFS(v)</code></pre>',
         [(2870, 'build the adjacency list from the edge list'),
          (529, 'BFS order: queue, mark visited on enqueue'),
          (2831, 'DFS order: recurse into each unvisited neighbour'),
          (188, 'clone graph: BFS/DFS plus a map old \u2192 new node')]),

        ('Grid / graph components (flood fill family)', 'count the blobs',
         '<p>Every unvisited cell or node starts a new DFS/BFS that floods its whole region. Count regions, or recolour '
         'them. Border-first variants flip whatever the border cannot reach.</p>',
         [(535, 'provinces: DFS from each unvisited node, count components'),
          (528, 'connected components: count components in an edge list'),
          (531, 'flood fill: recolour the 4-connected region'),
          (2833, 'number of islands: count 4-connected \u201c1\u201d regions'),
          (534, 'distinct islands: normalise each shape, count unique'),
          (537, 'surrounded regions: DFS from border O\u2019s, flip the rest'),
          (533, 'number of enclaves: flood from border land, count what is left'),
          (512, 'making a large island: size each island, try flipping each 0')]),

        ('Unit-weight / multi-source BFS', 'BFS = shortest steps',
         '<p>When every edge costs 1, plain BFS gives the shortest distance. Push <b>all</b> sources at once for '
         'multi-source problems; the level number is the answer.</p>',
         [(536, 'rotten oranges: multi-source BFS, count levels'),
          (530, 'nearest 1 (01-matrix): multi-source BFS from every 1'),
          (508, 'shortest path, unit weights: plain BFS distance'),
          (527, 'shortest path in a binary maze: BFS, stop at the target'),
          (509, 'word ladder I: BFS over words differing by one letter'),
          (510, 'word ladder II: BFS with parent links, rebuild all paths'),
          (2403, 'pacific atlantic: BFS/DFS from each ocean border, intersect')]),

        ('Cycle detection', 'back-edge found',
         '<p>Undirected: a visited neighbour that is not your parent is a cycle. Directed: a node still on the current '
         'DFS recursion stack is a cycle.</p>'
         '<pre><code>undirected: visit(u,parent); if visited[v] && v!=parent -> cycle\n'
         'directed:   pathVisited[u]=1; if pathVisited[v] -> cycle; pathVisited[u]=0 on exit</code></pre>',
         [(501, 'undirected: visited + parent'),
          (500, 'directed: DFS recursion-stack flag'),
          (506, 'eventual safe states: nodes not leading into any cycle'),
          (495, 'graph valid tree: connected and exactly V\u22121 edges')]),

        ('Topological sort (DAG order)', 'order a DAG',
         '<p>Only for DAGs. Kahn: repeatedly take indegree-0 nodes (BFS). DFS: push a node on exit, reverse the stack. '
         'A leftover node means a cycle.</p>'
         '<pre><code>Kahn: queue all indegree==0; pop u -> order; for v in adj[u]: if --indeg[v]==0: queue v</code></pre>',
         [(502, 'Kahn\u2019s algorithm: indegree-0 queue (BFS)'),
          (2821, 'topo via DFS: push on exit, reverse'),
          (504, 'course schedule I: an order exists iff no cycle'),
          (505, 'course schedule II: return the topo order'),
          (503, 'alien dictionary: derive edges from adjacent words, then topo')]),

        ('Bipartite / 2-colouring', 'two colours',
         '<p>Colour with two colours by BFS/DFS; a neighbour that already has your colour means it is not bipartite '
         '(there is an odd cycle).</p>',
         [(2813, 'two-colour via BFS/DFS, conflict \u2192 not bipartite')]),

        ('Weighted shortest path', 'pick by the weights',
         '<p>Unit weights use BFS (above). Otherwise: Dijkstra for non-negative, Bellman-Ford for negatives or a stop '
         'limit, Floyd-Warshall for all pairs, topo-relax for a DAG.</p>'
         '<pre><code>Dijkstra: PQ by dist; pop u (skip if d&gt;dist[u]); relax dist[v]=min(dist[v], d+w)\n'
         'Bellman-Ford: relax every edge V-1 times; a V-th improvement = negative cycle</code></pre>',
         [(507, 'shortest path in a DAG: topo order, then relax'),
          (2827, 'Dijkstra: PQ by distance, non-negative weights'),
          (525, 'path with minimum effort: Dijkstra minimising the max edge'),
          (764, 'network delay time: Dijkstra, take the farthest'),
          (524, 'number of ways to arrive: Dijkstra carrying a path count'),
          (523, 'minimum multiplications: BFS/Dijkstra over number states'),
          (519, 'cheapest flights within K stops: Bellman-Ford capped at K+1'),
          (2826, 'Bellman-Ford: relax V\u22121 times; detect negative cycle'),
          (522, 'Floyd-Warshall: all pairs, relax through every k'),
          (521, 'city with fewest neighbours: Floyd-Warshall then count')]),

        ('Minimum spanning tree', 'cheapest connecting tree',
         '<p>Connect all nodes with V\u22121 edges of minimum total weight. Prim grows from a node with a PQ; Kruskal '
         'sorts edges and unions endpoints with DSU, skipping cycles.</p>',
         [(2825, 'Prim\u2019s: grow the tree with a PQ of boundary edges'),
          (2823, 'Kruskal\u2019s: sort edges, union endpoints, skip cycles'),
          (517, 'MST weight: run Prim or Kruskal, sum the chosen edges')]),

        ('Disjoint Set Union (union-find)', 'same group?',
         '<p>find with path compression + union by rank/size gives near-O(1) \u201care these in the same component?\u201d. '
         'Reach for it whenever you keep merging things.</p>'
         '<pre><code>find(x): if p[x]!=x: p[x]=find(p[x]); return p[x]\nunion(a,b): attach smaller root under larger</code></pre>',
         [(516, 'DSU: find (path compression) + union (rank/size)'),
          (515, 'network connected: (components \u2212 1) spare cables needed'),
          (511, 'accounts merge: union accounts sharing an email'),
          (513, 'most stones removed: a component collapses to one stone'),
          (514, 'number of islands II: union each added cell, track count'),
          (1006, 'swim in rising water: union cells by rising time (or Dijkstra)')]),

        ('Advanced (Tarjan / Kosaraju)', 'low-link & SCC',
         '<p>Discovery/low times (Tarjan) find bridges and articulation points; two DFS passes on the transpose '
         '(Kosaraju) find strongly connected components.</p>',
         [(496, 'articulation points: Tarjan, removal disconnects the graph'),
          (497, 'bridges: Tarjan, an edge with low[v] > disc[u]'),
          (498, 'Kosaraju\u2019s SCC: order by finish time, DFS the transpose')]),
    ],
}

GUIDES = [TREES, GRAPHS]


def badge(p):
    d = p['difficulty']
    return f'<span class="badge badge-{d.lower()}">{d}</span>'


def tick(pid):
    if pid not in SOLVED:
        return '<td class="done-cell"></td>'
    title = html.escape('Solved on ' + ', '.join(SOLVED_ON.get(pid, ['your judges'])))
    return f'<td class="done-cell" title="{title}">✓</td>'


def problem_row(pid, cue):
    p = PROB.get(pid)
    if not p:
        return f'<tr><td>{pid}</td><td colspan="4"><em>missing id {pid}</em></td></tr>'
    link = f'{{{{ "/p/{pid}.html" | relative_url }}}}'
    title = html.escape(p['title'])
    return (f'<tr{" class=done" if pid in SOLVED else ""}><td>{pid}</td>'
            f'<td><a href="{link}">{title}</a></td><td>{badge(p)}</td>{tick(pid)}'
            f'<td class="cue">{html.escape(cue)}</td></tr>')


def render(guide):
    done = sum(1 for s in guide['sections'] for pid, _ in s[3] if pid in SOLVED)
    total = sum(len(s[3]) for s in guide['sections'])
    out = ['---', f'title: "Revise: {guide["title"]}"', 'description: "Pattern-first revision guide for '
           + guide['title'] + ' from Striver\'s A2Z / SDE / Blind-75 sheets."', '---',
           f'<p class="crumbs"><a href="{{{{ \'/\' | relative_url }}}}">Topics</a> › '
           f'<a href="{{{{ \'/revise/\' | relative_url }}}}">Revise</a> › <span>{html.escape(guide["title"])}</span></p>',
           f'<h1>Revise — {html.escape(guide["title"])}</h1>',
           f'<p class="revise-blurb">{guide["blurb"]}</p>',
           f'<p class="revise-stat">{total} problems across {len(guide["sections"])} patterns · {done} solved.</p>']
    if guide.get('fundamentals'):
        fund = ' · '.join(f'<a href="{{{{ "/p/{i}.html" | relative_url }}}}">{html.escape(PROB[i]["title"])}</a>'
                              for i in guide['fundamentals'] if i in PROB)
        out.append(f'<p class="revise-fund"><b>Fundamentals first:</b> {fund}.</p>')
    # patterns at a glance -> jump links
    out.append('<div class="atglance"><h2>Patterns in this guide</h2><ol>')
    for i, (title, tag, _key, probs) in enumerate(guide['sections'], 1):
        out.append(f'<li><a href="#pat-{i}">{html.escape(title)}</a> '
                   f'<span class="glance-tag">{html.escape(tag)}</span> '
                   f'<span class="glance-n">{len(probs)}</span></li>')
    out.append('</ol></div>')
    if guide.get('tips'):
        out.append('<div class="tipbox"><h2>Tips</h2><ul>')
        out += [f'<li>{t}</li>' for t in guide['tips']]
        out.append('</ul></div>')
    if guide.get('pitfalls'):
        out.append('<div class="pitbox"><h2>Common mistakes</h2><ul>')
        out += [f'<li>{t}</li>' for t in guide['pitfalls']]
        out.append('</ul></div>')
    for i, (title, tag, key, probs) in enumerate(guide['sections'], 1):
        out.append(f'<section class="pat" id="pat-{i}">')
        out.append(f'<h2>{i}. {html.escape(title)}<span class="pat-tag">{html.escape(tag)}</span></h2>')
        out.append(f'<div class="pat-key">{key}</div>')
        out.append('<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th>'
                   '<th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>')
        out += [problem_row(pid, cue) for pid, cue in probs]
        out.append('</tbody></table></section>')
    return '\n'.join(out) + '\n'


def render_index():
    out = ['---', 'title: "Revise"', 'permalink: /revise/', '---',
           '<h1>Revision guides</h1>',
           '<p>Each guide groups a topic’s problems by the technique you reach for, with a template and a '
           'one-line trigger per problem. Built for a fast pass the night before an interview.</p>',
           '<ul class="revise-list">']
    for g in GUIDES:
        total = sum(len(s[3]) for s in g['sections'])
        done = sum(1 for s in g['sections'] for pid, _ in s[3] if pid in SOLVED)
        out.append(f'<li><a href="{{{{ "/revise/{g["slug"]}.html" | relative_url }}}}">{html.escape(g["title"])}</a>'
                   f'<span class="count">{len(g["sections"])} patterns · {total} problems · {done} solved</span></li>')
    out += ['</ul>']
    return '\n'.join(out) + '\n'


def main():
    os.makedirs(os.path.join(ROOT, 'revise'), exist_ok=True)
    unknown = [pid for g in GUIDES for s in g['sections'] for pid, _ in s[3] if pid not in PROB]
    if unknown:
        print('WARNING unknown ids:', unknown)
    for g in GUIDES:
        open(os.path.join(ROOT, 'revise', f'{g["slug"]}.md'), 'w', encoding='utf-8').write(render(g))
    open(os.path.join(ROOT, 'revise', 'index.md'), 'w', encoding='utf-8').write(render_index())
    print(f'revise: {len(GUIDES)} guide(s),', ', '.join(f'{g["slug"]} ({sum(len(s[3]) for s in g["sections"])} problems)' for g in GUIDES))


if __name__ == '__main__':
    main()
