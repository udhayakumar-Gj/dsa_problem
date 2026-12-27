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

DP = {
    'slug': 'dp',
    'title': 'Dynamic Programming',
    'blurb': ('Grouped by the technique you reach for, following the DP track of your revise doc \u2014 not by '
              'difficulty. One method covers almost everything: (1) define the <b>state</b> (the few indices that '
              'pin down a subproblem), (2) write the <b>recurrence</b> as <b>pick / not-pick</b> (or the natural '
              'transition for grids and intervals), (3) <b>memoize</b> top-down on that state, then (4) optionally '
              '<b>tabulate</b> bottom-up and <b>space-optimise</b> to a row or two. Every card gives the state, the '
              'recurrence template and a one-line trigger; click a problem for the full walkthrough.'),
    'fundamentals': [1195],
    'tips': [
        'Write the <b>state</b> first: the smallest set of indices that fully describes a subproblem. \u201cWhat do '
        'I still need to decide, and what have I used up?\u201d \u2014 those become your parameters.',
        'Default to <b>pick / not-pick</b>. Most 1D, subsequence and knapsack problems are exactly: skip this item, '
        'or take it and move the index / shrink the target.',
        'Start <b>top-down</b> (recursion + memo): write the brute-force recursion, then cache on the state. Convert '
        'to <b>tabulation</b> only if you need it, and <b>space-optimise</b> last \u2014 correctness before cleverness.',
        '0/1 vs <b>unbounded</b>: if an item can be reused, the \u201cpick\u201d branch <b>stays at the same '
        'index</b> (<code>f(i, t\u2212a[i])</code>); 0/1 moves to <code>i\u22121</code>.',
        'Can\u2019t fix one split? It\u2019s a <b>partition DP</b>: loop every <code>k</code> in the interval and '
        'recurse on both sides. Burst balloons / MCM / stick cutting all share this shape.',
        'For counting problems <b>sum</b> the branches; for optimisation take <b>max / min</b>; for feasibility '
        '<b>OR</b> them \u2014 same recurrence, different combine.',
    ],
    'pitfalls': [
        'Memo array not initialised to a clear \u201cunfilled\u201d sentinel (e.g. <code>-1</code>) \u2014 then a '
        'real answer of 0 looks uncomputed and you recompute (or loop) forever.',
        'Base cases wrong or missing: handle <code>t==0</code> (often success) <b>separately</b> from '
        '<code>i&lt;0</code> (often failure). Draw the smallest input and check it by hand.',
        '0/1 knapsack family: the \u201cpick\u201d branch must go to <code>i\u22121</code>. Writing <code>f(i, '
        't\u2212a[i])</code> silently turns it into the <b>unbounded</b> version.',
        'String DP index offset: with a 1-based table, index 0 is the <b>empty prefix</b>, so compare '
        '<code>s1[i\u22121]</code> vs <code>s2[j\u22121]</code>, not <code>s1[i]</code>. Off-by-one here is the '
        'classic bug.',
        'Space-optimising a 0/1 knapsack in a 1D array: iterate the capacity <b>high \u2192 low</b>, or you reuse an '
        'item within the same row and get the unbounded answer.',
        'Circular problems (House Robber II and friends): don\u2019t DP the ring directly \u2014 run the linear DP '
        'twice (drop the first element, then drop the last) and take the max.',
        'Burst balloons / MCM: fix the right thing. For balloons <code>k</code> is the <b>last</b> balloon burst in '
        'the range, so its multiplied neighbours are the two range ends \u2014 not the first burst.',
        'No overlapping subproblems means DP buys nothing \u2014 it is greedy or plain recursion. Confirm the state '
        'actually recurs before you reach for a table.',
    ],
    'sections': [
        ('1D linear \u2014 the one-index line', 'the #1 starter',
         '<p>State is a single index <code>i</code>; the answer at <code>i</code> is built from a constant number of '
         'earlier answers. Write it as pick / not-pick (or \u201cthis step / that step\u201d), memoize on '
         '<code>i</code>, then roll the array down to two variables.</p>'
         '<pre><code>f(i): i==0 -&gt; base; i&lt;0 -&gt; 0\n'
         '      f(i) = combine(f(i-1), f(i-2), ...)   // e.g. f(i-1)+f(i-2), or max(f(i-1), a[i]+f(i-2))\n'
         'tabulate: dp[0]=base; for i: dp[i]=combine(dp[i-1], dp[i-2])\n'
         'space:    keep only prev, prev2</code></pre>',
         [(287, 'ways(i) = ways(i-1) + ways(i-2) \u2014 Fibonacci shape'),
          (288, 'frog: f(i) = min(f(i-1)+|h[i]-h[i-1]|, f(i-2)+|h[i]-h[i-2]|)'),
          (289, 'same, but loop the last K jumps and take the min'),
          (291, 'House Robber I: pick a[i]+f(i-2) vs not-pick f(i-1)'),
          (290, 'House Robber II (circular): run 0..n-2 and 1..n-1, take the max'),
          (2397, 'decode ways: (s[i]\u22600)\u00b7ways(i-1) + (valid 2-digit)\u00b7ways(i-2)'),
          (691, 'job scheduling: sort by end; pick (profit + best job ending \u2264 start via binary search) vs skip')]),

        ('2D / grids \u2014 move through a matrix', 'state = (row, col)',
         '<p>State is the cell <code>(r, c)</code> plus any extra (a last-column, or a second walker). You arrive '
         'from a fixed set of neighbours; take the best, or sum the counts. Recurse from the destination back to the '
         'start, memoize on the coordinates, then keep one or two rows.</p>'
         '<pre><code>f(r,c): off grid -&gt; 0 (or -INF for \u201cimpossible\u201d); start cell -&gt; base\n'
         '        f(r,c) = best over incoming moves of ( grid[r][c] + f(prev cell) )\n'
         'count paths: f = f(up) + f(left);  obstacle cell -&gt; 0\n'
         'space: keep only the previous row</code></pre>',
         [(292, 'f(day, last) = best over tasks \u2260 last of points + f(day-1, task)'),
          (2795, 'count: f(r,c) = f(r-1,c) + f(r,c-1); start corner = 1'),
          (300, 'same count, but an obstacle cell contributes 0'),
          (2797, 'min path sum: f(r,c) = grid[r][c] + min(f(r-1,c), f(r,c-1))'),
          (298, 'falling path: min of the 3 cells above (up-left, up, up-right)'),
          (299, 'triangle: fixed top, f(r,c) = a[r][c] + min(f(r+1,c), f(r+1,c+1))'),
          (769, 'cherry pickup: two walkers, state (row, col1, col2), 9 move pairs')]),

        ('Subsequences / knapsack \u2014 pick or not-pick', 'the master pattern',
         '<p>The pattern the whole topic rests on. State is <code>(index, target / capacity left)</code>. At each '
         'item choose <b>pick</b> (shrink the target; stay on the item if copies are unlimited) or <b>not-pick</b>. '
         'Memoize on <code>(i, t)</code>; tabulate as a 2D table; space-optimise to two rows.</p>'
         '<pre><code>f(i, t): t==0 -&gt; success (1 / true);  i&lt;0 -&gt; (t==0 ? success : fail)\n'
         '  notPick = f(i-1, t)\n'
         '  pick    = a[i]&lt;=t ? f(i-1, t-a[i])          // 0/1: move to i-1\n'
         '                      : (unbounded) f(i, t-a[i])  // stay at i\n'
         '  f = combine(pick, notPick)      // max / min / sum / OR</code></pre>',
         [(2804, 'subset sum = target: reach t==0 by pick/not-pick \u2192 true'),
          (321, 'partition equal subset: subset sum with target = total/2 (odd total \u2192 false)'),
          (318, 'count subsets with sum K: same recurrence, SUM the branches'),
          (317, 'count partitions with difference D: count subsets with sum (total+D)/2'),
          (320, 'min abs-diff partition: all reachable sums \u2264 total/2, minimise |total\u22122s|'),
          (324, 'target sum: +/\u2212 signs = count partitions with a given difference'),
          (315, '0/1 knapsack: pick (val + f(i-1, w-wt[i])) vs not-pick, maximise'),
          (2802, 'min coins: unbounded, pick stays at i; minimise count, base reach 0'),
          (2801, 'coin change II: unbounded, COUNT the ways to make the amount'),
          (325, 'unbounded knapsack: infinite copies \u2192 pick keeps index i'),
          (2803, 'rod cutting: unbounded knapsack, length = weight, price = value')]),

        ('DP on strings \u2014 two indices (i, j)', 'match \u2192 diagonal',
         '<p>State is two indices, one per string. If the characters match, consume both and add to the '
         '<b>diagonal</b>; otherwise branch and take the best. Memoize on <code>(i, j)</code>; tabulate with a +1 '
         'offset so index 0 is the empty prefix; walk the filled table to rebuild the actual string.</p>'
         '<pre><code>f(i, j): i==0 or j==0 -&gt; base (0, or j / i for edit distance)\n'
         '  s1[i]==s2[j] -&gt; 1 + f(i-1, j-1)                 // match: take the diagonal\n'
         '  else         -&gt; best( f(i-1, j), f(i, j-1) [, f(i-1, j-1)] )\n'
         'substring: reset to 0 on mismatch, track the max cell</code></pre>',
         [(308, 'LCS: match \u2192 1+f(i-1,j-1); else max(f(i-1,j), f(i,j-1))'),
          (2799, 'print LCS: walk the filled table backwards from (n, m)'),
          (309, 'longest common substring: match \u2192 1+diagonal, mismatch \u2192 0; track max'),
          (310, 'longest palindromic subsequence = LCS of s and reverse(s)'),
          (2800, 'min insertions to make palindrome = n \u2212 longest palindromic subseq'),
          (311, 'convert A\u2192B: (n\u2212lcs) deletions + (m\u2212lcs) insertions'),
          (313, 'shortest common supersequence: length n+m\u2212lcs; rebuild via the table'),
          (306, 'distinct subsequences: match \u2192 f(i-1,j-1)+f(i-1,j); else f(i-1,j)'),
          (307, 'edit distance: match \u2192 diagonal; else 1 + min(insert, delete, replace)'),
          (314, "wildcard: '?' = any one char; '*' = empty f(i-1,j) or one more f(i,j-1)")]),

        ('DP on stocks \u2014 a small state machine', 'state = holding?',
         '<p>Read it as a state machine over the days: the state is <code>(day, holding a share?, transactions '
         'left)</code> and each day you rest or flip by buying / selling. Memoize on those few dimensions; the whole '
         'family is one template with extra flags.</p>'
         '<pre><code>f(i, holding[, cap]): i==n -&gt; 0\n'
         '  holding: max( sell: price[i] + f(i+1, 0[, cap-1]),  rest: f(i+1, 1[, cap]) )\n'
         '  else   : max( buy:  -price[i] + f(i+1, 1[, cap]),   rest: f(i+1, 0[, cap]) )\n'
         'cooldown: after a sell jump to i+2;   fee: subtract it once per transaction</code></pre>',
         [(301, 'one transaction: track min price so far, best (price \u2212 min)'),
          (302, 'unlimited: buy/sell state, pocket every upward step'),
          (303, 'at most 2: add a transaction cap to the state'),
          (304, 'at most K: same template, cap runs 0..K'),
          (56, 'with cooldown: after selling, skip a day (jump to i+2)'),
          (305, 'with fee: unlimited, subtract the fee once per transaction')]),

        ('DP on LIS \u2014 longest increasing subsequence', 'carry the prev index',
         '<p>A subsequence that must strictly increase. The DP form carries the previously picked index: take '
         '<code>a[i]</code> only if it beats <code>a[prev]</code>. The O(n log n) form keeps a <code>tails</code> '
         'array and binary-searches. <code>dp[i]</code> = longest ending at <code>i</code> is what the variants '
         'extend.</p>'
         '<pre><code>f(i, prev): i==n -&gt; 0\n'
         '  notPick = f(i+1, prev)\n'
         '  pick    = (prev&lt;0 || a[i]&gt;a[prev]) ? 1 + f(i+1, i) : 0\n'
         '  f = max(pick, notPick)\n'
         'patience: for x, replace first tail &gt;= x (else append); len(tails) = LIS</code></pre>',
         [(2851, 'LIS: dp[i]=1+max(dp[j]) for j<i, a[j]<a[i]; or patience O(n log n)'),
          (851, 'print LIS: keep parent[] while filling dp, walk it back'),
          (603, 'largest divisible subset: sort, LIS where a[i] % a[j] == 0'),
          (640, 'longest string chain: sort by length, predecessor = drop one char'),
          (633, 'longest bitonic: LIS from left + LIS from right, combine at each i'),
          (780, 'number of LIS: carry length dp[i] AND a count cnt[i]'),
          (698, 'max-sum increasing subseq: maximise the sum, not the length')]),

        ('Partition / MCM \u2014 try every split', 'loop k in (i, j)',
         '<p>You cannot fix one split up front, so try <b>every</b> partition point and let recursion solve the '
         'pieces. State is an interval <code>(i, j)</code>; loop <code>k</code> across it and combine '
         '<code>[i, k]</code> with <code>[k+1, j]</code> plus the cost of joining. Memoize on <code>(i, j)</code>.</p>'
         '<pre><code>f(i, j): i &gt;= j -&gt; base (0)\n'
         '  best = INF / -INF\n'
         '  for k in i..j:\n'
         '      best = opt(best, f(i, k) + f(k+1, j) + costOfSplittingAt(k))\n'
         '  return best</code></pre>',
         [(327, 'MCM (memoized): f(i,j)=min over k of f(i,k)+f(k+1,j)+p[i-1]\u00b7p[k]\u00b7p[j]'),
          (2806, 'MCM bottom-up: same recurrence tabulated, i high\u2192low, j low\u2192high'),
          (328, 'cut the stick: pad cuts with 0 and n; piece cost = its length; try every cut'),
          (326, 'burst balloons: k = LAST balloon burst in (i,j), gain a[i-1]\u00b7a[k]\u00b7a[j+1]'),
          (276, 'boolean parenthesization: split at each operator, combine true/false counts'),
          (329, 'palindrome partition II: min cuts, f(i)=min 1+f(j+1) if s[i..j] palindrome'),
          (2854, 'same palindrome min-cuts, written as a front partition over (i, j)'),
          (810, 'partition for max sum: try last group length 1..k, fill with max\u00d7len'),
          (1004, 'super egg drop: try floor k, worst of break f(e-1,k-1) / survive f(e,n-k)')]),

        ('DP on squares & rectangles', 'best shape ending here',
         '<p>DP straight on the matrix, where the state at <code>(i, j)</code> is the best square (or histogram) that '
         '<b>ends</b> there. A <code>1</code> cell extends the smallest of its three neighbours; rectangles reduce '
         'to \u201clargest rectangle in a histogram\u201d run once per row.</p>'
         '<pre><code>squares: m[i][j]==1 ? dp[i][j] = 1 + min(up, left, up-left) : 0;  answer = sum of all dp\n'
         'rectangle: build a heights[] histogram per row, run max-histogram-area each row</code></pre>',
         [(2395, 'count square submatrices: dp[i][j]=1+min(up,left,diag); sum every cell'),
          (2860, 'maximal rectangle of 1s: per-row histogram \u2192 largest rectangle in histogram')]),
    ],
}

BINARY_SEARCH = {
    'slug': 'binary-search',
    'title': 'Binary Search',
    'blurb': ('Grouped by the technique you reach for, following the binary-search track of your revise doc. Every '
              'problem is the same loop \u2014 repeatedly halve a <b>monotonic</b> search space until it collapses '
              '\u2014 so the real skill is spotting what is sorted and deciding what to test at the middle. Two moves '
              'carry most of it: on a sorted array, <b>lower bound</b> (first index with <code>a[i] &gt;= x</code>) '
              'and <b>upper bound</b> (first with <code>a[i] &gt; x</code>) give search, floor/ceil and counts; when '
              'the array isn\u2019t sorted, <b>binary-search on the answer</b> \u2014 guess a value, write a '
              'feasibility check, and shrink the range. Each card has the template and a one-line trigger; click a '
              'problem for the full walkthrough.'),
    'tips': [
        'Fix <b>one</b> loop convention and keep it: closed <code>[lo, hi]</code> with <code>while lo&lt;=hi</code> '
        'and moves <code>lo=mid+1</code> / <code>hi=mid-1</code> is the safest. Never mix a half-open update into it.',
        'Compute the middle as <code>lo + (hi - lo) / 2</code>, not <code>(lo + hi) / 2</code> \u2014 the sum can '
        'overflow <code>int</code> for large bounds.',
        'Keep <b>lower bound</b> and <b>upper bound</b> in your head as primitives: first <code>a[i] &gt;= x</code> '
        'and first <code>a[i] &gt; x</code>. Floor, ceil, first/last occurrence and counts are all one of the two.',
        'Array not sorted, but the answer is a number with a <b>monotonic yes/no</b>? That is <b>BS on the '
        'answer</b>: set <code>lo</code>/<code>hi</code> to the extreme possible answers and search for the boundary '
        'where feasibility flips.',
        'For \u201cminimise the maximum\u201d / \u201cmaximise the minimum\u201d (cows, pages, painters, ship '
        'capacity), the feasibility check is a quick greedy sweep that counts groups or placements for the guessed '
        'value.',
        'Rotated array: <b>one half is always sorted</b>. Identify it from the three endpoints, test whether the '
        'target falls inside it, and recurse into the right half.',
    ],
    'pitfalls': [
        'Infinite loop from a bad update: with <code>while lo&lt;=hi</code> you must step past mid; with '
        '<code>while lo&lt;hi</code> and <code>hi=mid</code>, make sure <code>lo=mid+1</code> so the range always '
        'shrinks.',
        'Overflow in the midpoint: <code>(lo+hi)/2</code> can wrap. Always <code>lo+(hi-lo)/2</code> (and widen to '
        '<code>long</code> when values, not indices, are the search space).',
        'Lower vs upper bound differ only by <code>&gt;=</code> vs <code>&gt;</code>. Swapping them silently turns '
        'floor into ceil and first-occurrence into last.',
        'BS on the answer: get the <b>range</b> right. For min-of-max problems <code>lo</code> = the largest single '
        'element (one group must hold it) and <code>hi</code> = the total sum (one group holds everything).',
        'The feasibility function must be truly <b>monotonic</b> in the guess \u2014 if it flips back and forth, '
        'binary search returns nonsense. Confirm \u201cworks for x \u21d2 works for every looser x\u201d before coding.',
        'Rotated array with <b>duplicates</b>: when <code>a[lo]==a[mid]==a[hi]</code> you can\u2019t tell which half '
        'is sorted \u2014 shrink both ends by one, degrading to O(n) in the worst case.',
        'Median / kth of two arrays: binary-search the <b>shorter</b> array and guard the partition borders with '
        '<code>-\u221e</code> / <code>+\u221e</code> so an empty left or right side doesn\u2019t index out of range.',
        'Returning <code>mid</code> instead of the boundary: for bound-style searches the answer is usually '
        '<code>lo</code> (or the saved <code>ans</code>) after the loop, not the last <code>mid</code>. Check on a '
        '1- and 2-element input.',
    ],
    'sections': [
        ('BS on a sorted array \u2014 the two bounds', 'the alphabet',
         '<p>The whole topic grows from one loop. <b>Lower bound</b> = first index with <code>a[i] &gt;= x</code>; '
         '<b>upper bound</b> = first with <code>a[i] &gt; x</code>. Search, insert position, floor/ceil, first/last '
         'occurrence and counts are each one of those two with a small tweak.</p>'
         '<pre><code>search: while lo&lt;=hi: mid=lo+(hi-lo)/2; a[mid]==x -&gt; found; a[mid]&lt;x -&gt; lo=mid+1 else hi=mid-1\n'
         'lowerBound(x): first i with a[i]&gt;=x     // on a[mid]&gt;=x: ans=mid, hi=mid-1\n'
         'upperBound(x): first i with a[i]&gt;x\n'
         'count(x) = upperBound(x) - lowerBound(x)</code></pre>',
         [(81, 'plain binary search: compare mid, go left or right'),
          (80, 'lower bound: first index with a[i] >= x'),
          (82, 'upper bound: first index with a[i] > x'),
          (89, 'search-insert position = lower bound of x'),
          (86, 'floor = last a[i] <= x; ceil = first a[i] >= x (the lower bound)'),
          (85, 'first & last occurrence = lowerBound(x) and upperBound(x) - 1'),
          (229, 'count of x = upperBound(x) - lowerBound(x)')]),

        ('BS on a rotated array \u2014 find the sorted half', 'which half is sorted?',
         '<p>A rotation leaves <b>one half still sorted</b>. Read it off from <code>a[lo]</code>, <code>a[mid]</code>, '
         '<code>a[hi]</code>; if the target lies inside the sorted half, search it, otherwise search the other half. '
         'The minimum sits at the single \u201cdrop\u201d, and its index is the rotation count.</p>'
         '<pre><code>if a[lo]&lt;=a[mid]:              // left half sorted\n'
         '   a[lo]&lt;=x&lt;a[mid] ? hi=mid-1 : lo=mid+1\n'
         'else:                          // right half sorted\n'
         '   a[mid]&lt;x&lt;=a[hi] ? lo=mid+1 : hi=mid-1\n'
         'min: step toward the unsorted half; index of min = how many rotations</code></pre>',
         [(87, 'rotated search I (distinct): find the sorted half, then pick the side'),
          (88, 'rotated search II (duplicates): a[lo]==a[mid]==a[hi] -> shrink both ends'),
          (83, 'find minimum: move toward the unsorted half (the drop)'),
          (84, 'rotation count = index of the minimum element')]),

        ('BS on a broken shape \u2014 single element & peaks', 'local comparison',
         '<p>No global sort, but a local rule still halves the space. In a sorted array of pairs, the <b>parity</b> of '
         'the index tells you which side the lone element is on. For a peak, compare <code>a[mid]</code> with its '
         'neighbour and walk uphill.</p>'
         '<pre><code>single element: pairs line up (even, odd); past the lone one the parity flips -&gt; go to the broken side\n'
         'peak: a[mid]&gt;a[mid+1] ? hi=mid (peak is here/left) : lo=mid+1 (it still rises to the right)</code></pre>',
         [(2770, 'single element: before the lone one, pairs start at even indices \u2014 BS on parity'),
          (75, 'peak element: if a[mid] < a[mid+1] go right (uphill), else go left')]),

        ('BS on the answer \u2014 guess & check', 'the big one',
         '<p>When the array isn\u2019t sorted but the answer is a number with a <b>monotonic</b> <code>feasible(x)</code>, '
         'binary-search the value. Set <code>lo</code>/<code>hi</code> to the smallest/largest possible answer, write '
         'the feasibility check, and shrink toward the boundary. Every \u201cminimise the max\u201d / \u201cmaximise '
         'the min\u201d problem is this shape.</p>'
         '<pre><code>lo, hi = minPossible, maxPossible\n'
         'while lo&lt;=hi:\n'
         '   mid = lo+(hi-lo)/2\n'
         '   feasible(mid) ? (ans=mid, hi=mid-1)   // try to do better\n'
         '                 : lo=mid+1\n'
         'return ans   // the first/last value where feasible flips</code></pre>',
         [(92, 'square root: largest m with m*m <= n'),
          (91, 'nth root: largest m with m^n <= x (mind overflow)'),
          (93, 'smallest divisor: smallest d with sum(ceil(a[i]/d)) <= limit'),
          (94, 'Koko bananas: smallest speed k with hours(k) <= H'),
          (95, 'M bouquets: smallest day where you can cut M bouquets'),
          (161, 'ship within D days: smallest capacity with days(cap) <= D'),
          (600, 'kth missing positive: BS on index, missing before i = a[i] - (i+1)'),
          (73, 'aggressive cows: largest min-distance that still places all cows'),
          (74, 'book allocation: smallest max-pages so students needed <= m'),
          (79, 'split array largest sum: smallest max-subarray-sum with <= k parts'),
          (805, "painter's partition: smallest time so painters needed <= k"),
          (78, 'gas stations: smallest max gap achievable with k extra stations (BS on reals)')]),

        ('BS on a 2D matrix', 'flatten or stair-step',
         '<p>Two shapes. If every row continues the previous one (fully sorted), treat the grid as a single array of '
         'length <code>m*n</code> and BS once, mapping <code>mid</code> to <code>(mid/n, mid%n)</code>. If only rows '
         'and columns are sorted, <b>stair-step</b> from a corner. Row/column questions reduce to a per-row binary '
         'search.</p>'
         '<pre><code>fully sorted: one BS over m*n, cell = grid[mid/n][mid%n]\n'
         'row+col sorted: start top-right; x&lt;cell -&gt; left (col--), x&gt;cell -&gt; down (row++)\n'
         'row with max 1s: lowerBound(1) in each row; fewest zeros wins</code></pre>',
         [(66, 'row with max 1s: lowerBound(1) per row, keep the earliest'),
          (69, 'search 2D matrix (fully sorted): one BS over m*n, map mid to (r, c)'),
          (68, 'search 2D matrix II (row+col sorted): stair-step from the top-right corner'),
          (65, 'peak in 2D: BS on columns, take the row-max of mid, climb to the bigger neighbour'),
          (67, 'matrix median: BS on value, count elements <= mid across rows (per-row upperBound)')]),

        ('Median / kth of two sorted arrays \u2014 partition', 'partition the halves',
         '<p>Don\u2019t merge. Binary-search a cut in the <b>shorter</b> array; the cut in the other is fixed by how '
         'many elements the combined left half needs. Slide the cut until <code>maxLeft &lt;= minRight</code> across '
         'both, then the border values give the median (or the kth element). Use <code>-\u221e</code>/<code>+\u221e</code> '
         'for the empty sides.</p>'
         '<pre><code>cut1 in [0..m] on the shorter arr;  cut2 = half - cut1\n'
         'l1=a[cut1-1] r1=a[cut1]   l2=b[cut2-1] r2=b[cut2]    // -INF / +INF at the ends\n'
         'l1&lt;=r2 and l2&lt;=r1 ? answer is at the border : (l1&gt;r2 ? move cut1 left : move it right)</code></pre>',
         [(77, 'median of two sorted: partition so both left halves hold the smaller half'),
          (2767, 'kth of two sorted: same partition, with half = k')]),
    ],
}

BACKTRACKING = {
    'slug': 'backtracking',
    'title': 'Recursion + Backtracking',
    'blurb': ('Grouped by the technique you reach for, straight from your revise notes. One idea runs through '
              'almost all of it: <b>find the base case, at each step try every choice, recurse, then undo the '
              'choice</b> \u2014 that undo is the \u201cbacktrack\u201d. Two shapes do the heavy lifting: '
              '<b>pick / not-pick</b> on an index for subsequences, and a <b>for-loop from a start index</b> for '
              'combinations and permutations. Everything else is a <b>rule</b> or a <b>grid</b> layered on top. '
              'Each card has the template and a one-line trigger; click a problem for the full walkthrough.'),
    'fundamentals': [2400],
    'tips': [
        'Before writing a line, name three things: the <b>base case</b> (when do I record or stop?), the '
        '<b>choices</b> at this step, and what to <b>undo</b> after each choice. The body then writes itself.',
        'Two shapes cover most of it: <b>pick / not-pick</b> (recurse index+1 on both branches) for '
        'subsequences; a <b>for-loop from a start index</b> for combinations and permutations. Choose by '
        '\u201cdoes order matter, and can I reuse an element?\u201d',
        'Mutate one shared path in place, but <b>undo every change on the way back</b> \u2014 remove the last '
        'element, unmark the visited cell. A missing undo is the single most common bug.',
        'Duplicates in the input \u2192 <b>sort first</b>, then skip equal siblings '
        '(<code>arr[i]==arr[i-1]</code>). Sorting also lets you <b>prune</b>: once <code>arr[i] &gt; '
        'remaining</code> you can break.',
        '\u201cCount\u201d or \u201cdoes one exist\u201d need no stored paths \u2014 return an <b>int</b> '
        '(pick + not-pick) or a <b>boolean</b> (short-circuit the instant you succeed).',
        'Know the cost out loud: ~<b>2^n</b> subsequences, <b>n!</b> permutations, <b>k^n</b> for k choices '
        'over n slots \u2014 it is (number of leaves) \u00d7 (work per leaf).',
    ],
    'pitfalls': [
        'Forgetting the <b>undo</b>: you add to the path or mark a cell but never remove / unmark after the '
        'recursive call, so sibling branches run on stale state.',
        'Storing the mutable path directly \u2014 every stored result then points at the <b>same list</b>, which '
        'ends up empty. Store a <b>copy</b> (<code>new ArrayList&lt;&gt;(cur)</code>).',
        'Duplicate results: you didn\u2019t <b>sort + skip</b> equal values, or you skipped with '
        '<code>arr[i]==arr[i-1]</code> but dropped the <code>i&gt;start</code> guard and killed the first '
        'legitimate use too.',
        'Combination Sum I vs II: reuse allowed \u2192 recurse the <b>same index</b>; each element once \u2192 '
        'recurse <b>i+1</b>. Swapping these either misses repeats or loops forever.',
        'No pruning: without sorting and an <code>arr[i] &gt; target</code> break, combination searches walk '
        'dead branches and TLE.',
        'Grid backtracking without a <b>bounds + visited</b> check <i>before</i> recursing \u2192 out-of-range '
        'or revisiting the same cell forever.',
        'One-solution solvers (Sudoku, maze-exists, the first N-Queens board) must <b>return a boolean up the '
        'stack and stop at the first success</b>; ignoring that return keeps searching or loses the solved grid.',
        'Indexing <code>arr[i]</code> before the <code>i==n</code> base case \u2192 index out of bounds. Check '
        'the base case first.',
    ],
    'sections': [
        ('Pure recursion \u2014 one call on a smaller input', 'no choice tree',
         '<p>Recursion before backtracking: trust the call on the smaller input, define the base case, combine. '
         'Fast power halves the exponent; stack problems use the call stack itself as storage \u2014 pop, recurse '
         'on the rest, then place the value on the way back up.</p>'
         '<pre><code>f(n):  if base(n): return base_value;  return combine(n, f(smaller(n)))\n'
         'pow(x,n): h = pow(x, n/2); return n%2==0 ? h*h : h*h*x        // n&lt;0 -&gt; 1/pow(x,-n)</code></pre>',
         [(2855, 'fast power: h = pow(x, n/2); square it, \u00d7x when n is odd; n<0 -> 1/result'),
          (222, 'count good numbers: even spots = 5 even-digit choices, odd spots = 4 primes -> fast modular power'),
          (2862, 'atoi: consume one char per call \u2014 handle sign, then value = value*10 + digit'),
          (2858, 'sort a stack: pop the top, sort the rest, insert the popped value back in order'),
          (901, 'reverse a stack: pop all via recursion, insert each at the bottom on the way back')]),

        ('Subsequences \u2014 pick / not-pick', 'the workhorse',
         '<p>The core shape. At index <code>i</code> you branch twice: take <code>arr[i]</code> and recurse '
         '<code>i+1</code>, or skip it and recurse <code>i+1</code>. The base case is the end of the array \u2014 '
         'that leaf is one subsequence. Count by returning pick+not-pick; check-exists by short-circuiting on '
         'success; kill duplicates (Subsets II) by sorting and skipping a run of equal values.</p>'
         '<pre><code>f(i, cur):\n  if i == n: record(cur); return             // leaf = one subsequence\n'
         '  cur.add(arr[i]); f(i+1, cur)                // pick\n'
         '  cur.removeLast(); f(i+1, cur)               // not-pick  (undo the add!)</code></pre>',
         [(867, 'subsets I: pick / not-pick at each index; every leaf is one subset'),
          (878, 'power set: same pick / not-pick, or map bits 0..2^n\u22121 to elements'),
          (2805, 'subset sums: carry the running sum, record it at the leaf'),
          (879, 'subsequence with sum K exists: pick / not-pick, return true the moment the sum hits K'),
          (880, 'count subsequences with sum K: return pick + not-pick; at i==n add 1 if sum==K'),
          (868, 'subsets II: sort, then in the not-pick / loop branch skip arr[i]==arr[i-1] to drop duplicates')]),

        ('Combinations \u2014 loop from a start index', 'for-loop recursion',
         '<p>The other shape: loop over candidates from a <code>start</code> index, pick one, recurse, undo. '
         'Recurse the <b>same</b> index to allow reuse; recurse <b>i+1</b> to use each once; skip '
         '<code>arr[i]==arr[i-1]</code> inside the loop to avoid duplicate combos. Sort so you can prune once a '
         'candidate exceeds the remaining target.</p>'
         '<pre><code>f(start, target, cur):\n  if target == 0: record(cur); return\n'
         '  for i = start..n-1:\n    if arr[i] &gt; target: break                  // sorted -> prune\n'
         '    if i&gt;start &amp;&amp; arr[i]==arr[i-1]: continue    // skip duplicate (II)\n'
         '    cur.add(arr[i]); f(i or i+1, target-arr[i], cur); cur.removeLast()   // undo</code></pre>',
         [(864, 'combination sum I: unlimited reuse -> recurse the SAME index i'),
          (865, 'combination sum II: sorted, each once; skip arr[i]==arr[i-1] in the loop, recurse i+1'),
          (866, 'combination sum III: fixed count k drawn from 1..9; stop when size==k and target==0'),
          (875, 'letter combinations: map each digit -> its letters, loop them, recurse the next digit')]),

        ('Permutations \u2014 every ordering', 'fix a position',
         '<p>Order matters, so each position may use any <b>unused</b> element. Keep a <code>used[]</code> flag '
         '(or swap the element into place), recurse the next position, then undo both. The base case is all '
         'positions filled. K-th permutation is the exception \u2014 don\u2019t enumerate, pick each digit '
         'directly with factorials.</p>'
         '<pre><code>perm(cur, used):\n  if cur.size == n: record(cur); return\n'
         '  for i = 0..n-1:\n    if used[i]: continue\n    used[i]=true; cur.add(arr[i])\n'
         '    perm(cur, used)\n    cur.removeLast(); used[i]=false             // undo both</code></pre>',
         [(821, 'permutations of a string: used[] flag (or swap) to fix each slot; undo on return'),
          (818, 'k-th permutation sequence: don\u2019t list all \u2014 fix each digit via (k-1)/(n-1)!, then shrink k and n')]),

        ('Partition & build a string under a rule', 'cut / grow with a check',
         '<p>Walk a cut point or a build position; make a move only when a rule holds, recurse, then undo. '
         'Palindrome partitioning cuts where the prefix is a palindrome; parentheses add \u201c(\u201d while '
         'open&lt;n and \u201c)\u201d while close&lt;open; the binary-string rule forbids two 1s in a row. '
         'Word-break tries every dictionary prefix (memoise the index); expression-add-operators carries the '
         'running value and last operand so it can handle \u00d7.</p>'
         '<pre><code>solve(index, path):\n  if index == n: record(path); return\n'
         '  for each choice c legal at index:          // palindrome? bracket ok? digit rule?\n'
         '    apply c; solve(next(index), path); undo c</code></pre>',
         [(871, 'palindrome partitioning: cut at every i where s[start..i] is a palindrome, recurse the rest'),
          (876, 'generate parentheses: add "(" while open<n, ")" while close<open; leaf when both ==n'),
          (493, 'binary strings w/o consecutive 1s: may always add 0; add 1 only if the previous char is not 1'),
          (4, 'word break (can split?): try every dictionary prefix, recurse the suffix; memoise the index'),
          (2757, 'word break, print all ways: same prefix split, collect the full sentence at each complete cut'),
          (3, 'expression add operators: between digits try +, \u2212, \u00d7 or glue; track value & last operand for \u00d7')]),

        ('Grid & constraint \u2014 place \u2192 recurse \u2192 undo', 'classic backtracking',
         '<p>The textbook loop: try a placement, check it is safe/legal, recurse; if the branch fails, undo it and '
         'try the next. Mark visited and unmark on return. One-solution solvers return a boolean up the stack and '
         'stop at the first success. Sudoku box of cell (r,c) is index <code>3*(r/3)+c/3</code>; cell j inside a '
         'box sits at row <code>3*(r/3)+j/3</code>, col <code>3*(c/3)+j%3</code>.</p>'
         '<pre><code>solve(pos):\n  if pos past end: return true                  // or record a full solution\n'
         '  for each choice at pos:\n    if !safe(choice): continue\n'
         '    place(choice)\n    if solve(next(pos)): return true            // stop at first solution\n'
         '    unplace(choice)                             // backtrack\n  return false</code></pre>',
         [(872, 'rat in a maze: move D/L/R/U if in-bounds, open and unvisited; mark, recurse, unmark'),
          (874, 'word search: from each cell match letters in 4 directions, mark visited, backtrack on mismatch'),
          (870, 'N-Queens: one queen per column; safe() checks the row and both diagonals; backtrack'),
          (869, 'M-colouring: colour node by node; a colour is safe if no neighbour already has it; backtrack'),
          (873, 'sudoku solver: try 1\u20139 in each empty cell, keep it if valid in row/col/box, else reset and backtrack')]),
    ],
}

ARRAYS = {
    'slug': 'arrays',
    'title': 'Arrays',
    'blurb': ("Grouped by the technique you reach for, not by difficulty, following the arrays section of your "
              "revise doc. Three moves cover most of it: <b>one pass carrying a running state</b> (a max, a count, "
              "Kadane's sum); <b>a hash map or prefix sum</b> to turn an O(n\u00b2) scan into O(n); and <b>sort, "
              "then two pointers</b> once order helps. The rest are specific tricks \u2014 the array indexing "
              "itself, counting across a merge sort, the matrix drills \u2014 worth memorising cold. Each card has "
              "the template and a one-line trigger; click a problem for the full walkthrough."),
    'fundamentals': [41, 38, 2764],
    'tips': [
        'Reach for the simplest pass first: can you answer in <b>one scan with a running variable</b>? Most '
        '\u201ceasy / medium\u201d array problems are exactly that \u2014 don\u2019t sort if you don\u2019t have to.',
        'Stuck at O(n\u00b2) over pairs or subarray sums? Add a <b>hash map</b>: store what you\u2019ve seen and look '
        'up the <b>complement</b>. <b>Prefix sum + map</b> is the subarray-sum workhorse.',
        'Once the array is (or can be) <b>sorted</b>, think <b>two pointers</b> \u2014 move the one that brings you '
        'closer to the target. It collapses a nested loop into one pass.',
        'Values in <code>1..n</code>? The array can <b>index itself</b>: negate a slot as a \u201cseen\u201d flag, or '
        'run Floyd\u2019s cycle on <code>i \u2192 a[i]</code> \u2014 O(1) extra space.',
        'Rotate an array = <b>three reversals</b>; rotate a matrix = <b>transpose then reverse each row</b>. Memorise '
        'these two, they recur everywhere.',
        'Counting pairs across a sorted order (inversions, reverse pairs) \u2192 piggyback on <b>merge sort</b> and '
        'count during the merge, O(n log n) not O(n\u00b2).',
    ],
    'pitfalls': [
        'Overflow: a sum of ints can blow past <code>int</code> range (<b>prefix sums</b>, 3-sum targets, '
        '<code>n(n+1)/2</code>). Use <code>long</code>.',
        'Rotation off-by-one: take <code>k %= n</code> first, or you reverse out of bounds when <code>k \u2265 n</code>.',
        '3-sum / 4-sum: <b>skip duplicate values</b> for every pointer (the fixed index and both <code>l</code>/'
        '<code>r</code>) or you emit the same tuple repeatedly.',
        'Prefix-sum count: seed the map with <code>{0: 1}</code> (prefix 0 seen once) or you miss subarrays that '
        'start at index 0. For the <b>longest-length</b> variant, store only the <b>first</b> index of each prefix.',
        'Kadane on an all-negative array: initialise <code>best = a[0]</code>, not 0, or you wrongly return 0.',
        'Majority-II: a candidate that survives voting still needs a <b>second pass to verify</b> it really exceeds '
        'n/3 \u2014 voting only shortlists two.',
        'Dutch-flag: after swapping with <code>high</code> do <b>not</b> advance <code>mid</code> (the value swapped '
        'in is unexamined); after swapping with <code>low</code>, advance both.',
        'Set-matrix-zeroes via the first row/col as flags: handle <b>column 0 with its own flag</b>, since cell '
        '(0,0) can\u2019t encode both a zero row and a zero column.',
        'Find-the-duplicate with Floyd: keep the array <b>unmodified</b> with values in 1..n \u2014 the answer is the '
        'cycle <b>entry</b>, not the meeting point.',
    ],
    'sections': [
        ('Linear scan / running state', 'track as you go',
         '<p>One pass (left to right, or right to left) carrying a running best / count / sum. O(n) time, O(1) '
         'space \u2014 no sort, no extra array. Most easy-to-medium array problems are this and nothing more.</p>'
         '<pre><code>best = seed\nfor x in a:\n  update running state from x      // count, max, sum...\n'
         '  best = better(best, running)      // commit the answer so far</code></pre>',
         [(41, "scan until you hit the target, else return -1"),
          (38, "one pass, keep the max seen"),
          (43, "track largest and second-largest together in one pass (no sort)"),
          (379, "compare each adjacent pair a[i-1] <= a[i], fail fast"),
          (42, "count the run of 1s, reset to 0 on a zero"),
          (30, "scan from the right, keep the max-so-far"),
          (29, "Kadane: running sum; drop it to 0 when it turns negative"),
          (2761, "Kadane, but remember start/end whenever the sum restarts"),
          (2798, "track the min price so far; profit = price - min"),
          (24, "carry both max and min products (a negative swaps them)")]),

        ('In-place rearrange & rotation', 'overwrite in place',
         '<p>Rearrange the array itself with a <b>write pointer</b> or a few swaps \u2014 no second array. Partition '
         'by a rule, or reverse in parts to rotate.</p>'
         '<pre><code>write = 0\nfor read in 0..n-1:\n  if keep(a[read]): a[write++] = a[read]   // compact in place\n'
         'rotate by k: reverse(0,k-1); reverse(k,n-1); reverse(0,n-1)</code></pre>',
         [(2764, "write pointer advances only on a new value"),
          (46, "write the non-zeros forward, then fill the tail with 0"),
          (2762, "Dutch national flag: low / mid / high three-way partition"),
          (34, "place positives at even indices, negatives at odd"),
          (40, "save a[0], shift everything left, drop it at the end"),
          (39, "reverse [0,k), reverse [k,n), then reverse the whole")]),

        ('Hashing \u2014 seen-set & lookups', 'remember what you saw',
         '<p>Trade space for time: a HashSet / HashMap answers \u201cseen it?\u201d or \u201chow many?\u201d in O(1), '
         'turning an O(n\u00b2) scan into O(n).</p>'
         '<pre><code>seen = {}\nfor x in a:\n  if need(x) in seen: return ...     // complement / duplicate\n'
         '  seen.add(x)                          // or seen[x]++</code></pre>',
         [(37, "for each x, look up target - x in the map"),
          (2392, "add to a set; a clash means a duplicate"),
          (2835, "set; begin a run only where x-1 is absent, then extend upward")]),

        ('Prefix sum + hash map', 'running sum, stored',
         '<p>A subarray sum = <code>prefix[j] - prefix[i]</code>. Carry the running prefix and a map of prefixes '
         'seen; the complement gives you the subarray in O(n). The same idea works with <b>xor</b> instead of +.</p>'
         '<pre><code>sum = 0; seen = {0: -1}   // or {0: 1} when counting\nfor i, x in enumerate(a):\n  sum += x\n'
         '  check (sum - K) in seen    // longest length, or a count\n  record sum -> i   // first index only, for length</code></pre>',
         [(2836, "all positive: a two-pointer window grows and shrinks"),
          (564, "map the first index of each prefix sum; want prefix - K"),
          (605, "a prefix sum seen before means a zero-sum stretch between"),
          (561, "add the count of prefix (sum - K) seen so far"),
          (562, "running xor; add the count of (xor ^ K) seen so far")]),

        ('Cancellation tricks (voting & xor)', 'pairs cancel',
         '<p>Find the odd one out by cancellation. Moore\u2019s voting cancels two <i>different</i> values against '
         'each other; xor cancels two <i>equal</i> values to 0. Whatever survives is the answer.</p>'
         '<pre><code>vote: if cnt==0: cand=x; cnt += (x==cand ? 1 : -1)   // majority > n/2\n'
         'xor : ans = 0; for x in a: ans ^= x                    // equal pairs vanish</code></pre>',
         [(22, "Moore\u2019s voting: one candidate survives the cancellations"),
          (23, "at most two can beat n/3: vote for two, then verify"),
          (2793, "xor the whole array; the twice-seen values cancel to 0")]),

        ('Index as hash / cyclic', 'the array indexes itself',
         '<p>When values sit in <code>1..n</code>, a value can point at an index. Mark by negating / swapping into '
         'place, or treat <code>i \u2192 a[i]</code> as a linked list and find its cycle \u2014 O(1) extra space.</p>'
         '<pre><code>mark : for x: a[abs(x)-1] *= -1; a still-positive slot = missing\n'
         'Floyd: slow=a[slow]; fast=a[a[fast]]; meet; then walk to the entry</code></pre>',
         [(44, "xor with 1..n, or n(n+1)/2 - sum"),
          (465, "Floyd\u2019s cycle on i -> a[i]; the cycle entry is the duplicate"),
          (21, "two equations (sum and sum of squares), or index-marking")]),

        ('Sliding window', 'grow right, shrink left',
         '<p>Extend the window with the right edge; while a condition is broken, shrink it from the left; track the '
         'best. For \u201cexactly K\u201d, count <code>atMost(K) \u2212 atMost(K\u22121)</code>. A fixed window just '
         'adds the new element and drops the one k behind.</p>'
         '<pre><code>l=0; for r in 0..n-1: add(a[r])\n  while broken(): remove(a[l]); l++\n  best = max(best, r-l+1)</code></pre>',
         [(2857, 'longest substring without repeating: shrink when a char repeats'),
          (930, 'max consecutive ones III: longest window with at most K zeros'),
          (926, 'fruit into baskets: longest window with at most 2 distinct'),
          (927, 'longest repeating char replacement: window where len \u2212 maxFreq \u2264 K'),
          (928, 'longest substring with at most K distinct: shrink when distinct > K'),
          (988, 'subarrays with K distinct: atMost(K) \u2212 atMost(K\u22121)'),
          (923, 'binary subarrays with sum: atMost(goal) \u2212 atMost(goal\u22121)'),
          (924, 'count nice subarrays: odd numbers, atMost(k) \u2212 atMost(k\u22121)'),
          (925, 'substrings with all three characters: count windows once all present'),
          (922, 'max points from cards: fixed window of n\u2212k, minimise the middle'),
          (931, 'minimum window substring: expand to cover, then shrink to minimise'),
          (279, 'distinct numbers in each subarray: fixed window + frequency map')]),

        ('Sorting + two pointers', 'sort, then converge',
         '<p>Sort first, then walk two (or more) pointers inward \u2014 the sortedness tells you which way to move, '
         'replacing a nested loop. The same two-pointer walk also merges two sorted arrays.</p>'
         '<pre><code>sort(a)\nfor i:\n  l=i+1; r=n-1\n  while l<r: s=a[i]+a[l]+a[r]; s<0 -> l++ ; s>0 -> r-- ; '
         'else record + skip dups</code></pre>',
         [(27, "sort; fix one, two pointers on the rest; skip duplicates"),
          (28, "sort; fix two, two pointers on the rest; skip duplicates"),
          (25, "two pointers from the junction, or the shrinking-gap method"),
          (48, "merge-walk both sorted arrays, emit each value once")]),

        ('Matrix', 'walk the 2-D grid',
         '<p>2-D is just indices with bounds. Shrink four walls for a spiral; transpose then reverse rows to rotate; '
         'use row 0 and column 0 as flags to zero out in O(1) space.</p>'
         '<pre><code>rotate 90\u00b0: transpose, then reverse each row\n'
         'spiral   : top / bottom / left / right walls, peel and shrink</code></pre>',
         [(33, "four shrinking walls: top, right, bottom, left"),
          (35, "transpose, then reverse each row"),
          (911, "use row 0 and column 0 as the zero-flags, O(1) space")]),

        ('Intervals', 'sort by start, sweep',
         '<p>Sort by start, then sweep once: extend the current interval while the next one overlaps, otherwise '
         'close it and open a new one.</p>'
         '<pre><code>sort by start\nfor iv in a:\n  if iv.start <= cur.end: cur.end = max(cur.end, iv.end)\n'
         '  else: output cur; cur = iv</code></pre>',
         [(715, "sort by start, extend the current while the next overlaps")]),

        ('Divide & conquer (count across the merge)', 'merge-sort counting',
         '<p>Piggyback on merge sort: while merging two sorted halves, each time a right-side element jumps ahead of '
         'left-side ones you have found that many pairs \u2014 counting in O(n log n), not O(n\u00b2).</p>'
         '<pre><code>mergeSort(l,r): split; recurse; count while merging\n'
         'inversion: when a[j] (right) < a[i] (left), add (mid - i + 1)</code></pre>',
         [(20, "count the left elements still unmerged when a right one is smaller"),
          (26, "an extra pass counting a[i] > 2*a[j] before the normal merge")]),

        ('Arrangement / math', 'construct by rule',
         '<p>No single template \u2014 each is a specific constructive rule worth memorising. Next permutation walks a '
         'precise dance; the others build the answer from a formula or from prefix/suffix products.</p>'
         '<pre><code>next perm: rightmost dip a[i]<a[i+1]; swap with next-greater; reverse the suffix\n'
         'product-except-self: one prefix-product pass, then one suffix-product pass</code></pre>',
         [(31, "rightmost dip, swap with its next-greater, reverse the tail"),
          (813, "each entry is the sum of the two above it (nCr)"),
          (2404, "prefix products times suffix products, no division")]),
    ],
}

STACKS = {
    'slug': 'stacks',
    'title': 'Stacks and Queues',
    'blurb': ('Grouped by the technique you reach for, not by difficulty, following the stacks-and-queues section '
              'of your revise doc. Two structures, a handful of moves. (1) A stack’s superpower is to '
              '<b>remember the last unresolved thing until its match arrives</b> — that is brackets, expression '
              'evaluation, and every <b>monotonic stack</b>, where you pop while the incoming element beats the top. '
              '(2) A queue or <b>deque</b> carries order-preserving and <b>windowed</b> work. Each card has the '
              'template and a one-line trigger; click a problem for the full walkthrough.'),
    'fundamentals': [390, 387, 392, 389],
    'tips': [
        'Reach for a <b>stack</b> the moment you read <i>previous / next greater or smaller</i>, <i>nearest</i>, '
        '<i>balanced</i>, <i>undo / redo</i>, <i>evaluate an expression</i>, or <i>remove to keep a monotonic '
        'order</i> — those keywords almost always mean push / pop.',
        '<b>Monotonic-stack recipe:</b> decide (a) increasing or decreasing, (b) store <b>indices</b>, not values '
        '(you usually need the distance), (c) pop while the top <b>loses</b> to the current element — the thing '
        'you pop has just found its answer.',
        'Next vs previous, greater vs smaller is two knobs: scan <b>left→right</b> for <i>previous</i>, '
        '<b>right→left</b> for <i>next</i>; keep a <b>decreasing</b> stack for <i>greater</i>, an '
        '<b>increasing</b> one for <i>smaller</i>.',
        '<b>Circular array</b> (next greater II): loop <code>2n</code> times using <code>i % n</code>, or imagine '
        'the array appended to itself.',
        'A <b>monotonic deque</b> is the sliding-window form of a monotonic stack: drop stale indices off the '
        '<b>front</b> (out of window) and smaller tails off the <b>back</b>; the front is the window extreme.',
        'Every index is pushed and popped <b>once</b>, so these run in O(n) even with a nested <code>while</code> '
        '— don’t let the inner loop fool you into reading it as O(n²).',
    ],
    'pitfalls': [
        'Array stack / queue: guard underflow and overflow, and a <b>circular</b> queue needs '
        '<code>(tail+1)%cap</code> plus a <b>count</b> to tell full from empty.',
        'Storing <b>values</b> in a monotonic stack when you needed <b>indices</b> (span, area, distance). Store the '
        'index and read the value via <code>arr[stack.top()]</code>.',
        'Strict vs non-strict comparison (<code>&gt;</code> vs <code>&gt;=</code>) double-counts or skips equal '
        'elements — <i>sum of subarray minimums</i> must break ties on exactly one side.',
        '<b>Largest rectangle:</b> no sentinel. Append a 0-height bar and treat the empty stack as index −1 so '
        'every bar is popped and measured.',
        '<b>Trapping rain water:</b> water over a bar is <code>min(maxLeft, maxRight) − height</code>, never one '
        'side alone; clamp negatives to 0.',
        '<b>Expression conversion:</b> mishandling operator <b>precedence</b> and the right-associative '
        '<code>^</code>; and for <i>prefix</i> you reverse the string, swap brackets, convert, then reverse the '
        'result.',
        '<b>Min stack:</b> push the min <b>alongside</b> each value (a pair) or use the encoded-value trick — a '
        'single shared min variable breaks after a pop.',
        '<b>LRU / LFU:</b> updating the hashmap but forgetting to <b>relink the node</b> (or vice-versa). Every '
        '<code>get</code> / <code>put</code> keeps both in sync, and <code>put</code> on an existing key updates, it '
        'does not add a duplicate.',
    ],
    'sections': [
        ('Implement the core structures', 'the alphabet',
         '<p>Know the four structures cold before the patterns: array (fixed, index + size), linked list (grows '
         'freely), and the two cross-implementations. This is the warm-up most interviews open with.</p>'
         '<pre><code>stack(array): push a[++top]=x; pop returns a[top--]\n'
         'queue(array): enqueue a[rear++]; dequeue a[front++]   // circular: %cap + count\n'
         'stack↔queue: make one op O(n) (push- or pop-costly), the other O(1)</code></pre>',
         [(390, 'array + top index: push / pop / peek in O(1)'),
          (387, 'array as a circular queue: front, rear, size, wrap with %cap'),
          (391, 'linked list: push / pop at the head'),
          (388, 'linked list: enqueue at tail, dequeue at head (keep both pointers)'),
          (392, 'stack using 2 queues: make push O(n) by rotating, pop O(1)'),
          (2808, 'stack using 1 queue: after each enqueue, rotate it size−1 times'),
          (389, 'queue using 2 stacks: amortised O(1), move between in / out stacks'),
          (936, 'sort a stack with recursion: pop all, insert each into its sorted place')]),

        ('Valid parentheses & min-stack', 'match & track',
         '<p>The two simplest one-pass stack uses. Brackets: push openers, every closer must match the current top. '
         'Min stack: carry the running minimum next to each value so <code>getMin</code> stays O(1).</p>'
         '<pre><code>balanced: open? push; close? empty or top≠match → false; end: stack must be empty\n'
         'minStack: push (x, min(x, curMin)); getMin = top.min</code></pre>',
         [(966, 'push openers, each closer matches the top; empty at the end = valid'),
          (958, 'store (value, min-so-far) per entry; push / pop / top / getMin all O(1)'),
          {'title': 'Longest Valid Parentheses', 'site': 'LeetCode', 'link': 'https://leetcode.com/problems/longest-valid-parentheses/',
           'cue': 'stack of indices; keep a base index of the last unmatched ")"'}]),

        ('Expression conversion (infix ↔ prefix ↔ postfix)', 'operator stack',
         '<p>One shunting-yard engine covers all six. Operands go straight to output; operators wait on a stack by '
         '<b>precedence</b> (right-associative <code>^</code>); brackets gate the flush. Prefix work = reverse, swap '
         'brackets, run the postfix logic, reverse back.</p>'
         '<pre><code>infix→postfix: operand→out; \'(\' push; \')\' pop to \'(\'; op: pop while prec(top)≥prec(op), then push\n'
         'from postfix: scan L→R, on an operator pop two operands, push the combined string\n'
         'from prefix : scan R→L, same idea</code></pre>',
         [(586, 'infix→postfix: operator stack by precedence, flush on ) and at the end'),
          (587, 'infix→prefix: reverse + swap brackets → infix→postfix → reverse the result'),
          (824, 'postfix→infix: pop two operands, wrap (a op b), push back'),
          (848, 'prefix→infix: scan right→left, pop two, wrap (a op b)'),
          (849, 'prefix→postfix: scan right→left, pop two, emit a b op'),
          (825, 'postfix→prefix: scan left→right, pop two, emit op a b')]),

        ('Monotonic stack — next / previous greater or smaller', 'the #1 pattern',
         '<p>The highest-value stack pattern. Keep a monotonic stack of <b>indices</b>; when the incoming element '
         'breaks the order, each index you pop has just found its nearest greater / smaller neighbour. Scan direction '
         'picks previous vs next; stack order picks greater vs smaller.</p>'
         '<pre><code>next greater: scan R→L; while stack and a[top]≤a[i]: pop; ans[i]=top or -1; push i\n'
         'circular (NGE II): run i from 2n−1 down to 0, index with i%n\n'
         'stock span: previous-greater index; span = i − prevGreaterIndex</code></pre>',
         [(968, 'next greater I: monotonic stack, map each value → its NGE'),
          (969, 'next greater II (circular): iterate 2n with i%n over a decreasing stack'),
          (768, 'next smaller: same loop, pop while top ≥ current'),
          {'title': 'Previous Greater Element', 'site': 'GFG', 'link': 'https://www.geeksforgeeks.org/problems/previous-greater-element/1',
           'cue': 'scan left→right; nearest greater to the left'},
          {'title': 'Previous Smaller Element', 'site': 'GFG', 'link': 'https://www.geeksforgeeks.org/problems/previous-smaller-element/1',
           'cue': 'scan left→right; nearest smaller to the left'},
          (285, 'count of greater elements to the right: monotonic stack / BIT'),
          (964, 'stock span: previous-greater index, span = i − that index'),
          (970, 'remove K digits: monotonic-increasing greedy, pop while top > digit and k > 0')]),

        ('Stack simulation — collide & cancel', 'pop on a rule',
         '<p>Push elements, but on arrival pop the top while a <b>collision rule</b> holds. The stack keeps the '
         'survivors.</p>'
         '<pre><code>asteroid: a left-mover meets a right-mover on top → compare sizes, pop the loser (or both)\n'
         'celebrity: eliminate pairwise — the one who knows the other is out — then verify the survivor</code></pre>',
         [(967, 'asteroid collision: pop while a surviving right-mover meets a smaller left-mover'),
          (957, 'celebrity: eliminate candidates (stack / two pointers), then verify the row and column')]),

        ('Monotonic stack — histogram, area & contribution', 'sum over spans',
         '<p>For each element find the <b>span</b> where it is the extreme, using previous / next smaller (or '
         'greater); then turn that span into an area, a count, or trapped water. One monotonic pass finds the '
         'boundaries.</p>'
         '<pre><code>largest rect: increasing stack; on a smaller bar pop, area = h × (i − prevSmaller − 1)\n'
         'subarray min: contribution = a[i] × (i − PSE) × (NSE − i), summed\n'
         'trap water  : water[i] = min(prefMax, sufMax) − h[i]</code></pre>',
         [(959, 'largest rectangle in histogram: increasing stack, pop on a smaller bar, measure area'),
          (962, 'maximal rectangle: build a histogram per row, run largest-rectangle on each row'),
          (687, 'max of minimums for every window size: NSE + PSE give each element’s window, fill by span length'),
          (971, 'sum of subarray minimums: each a[i] contributes a[i] × (i − PSE) × (NSE − i)'),
          (972, 'sum of subarray ranges: (sum of maxes − sum of mins), each by contribution'),
          (965, 'trapping rainwater: prefix / suffix max (or two pointers); water = min(L, R) − h')]),

        ('Monotonic deque — sliding window', 'window extreme',
         '<p>A deque of <b>indices</b> held in decreasing value order. Drop indices that fell out of the window off '
         'the front, drop smaller tails off the back; the front is the window maximum.</p>'
         '<pre><code>for i: if front ≤ i−k: popFront; while a[back] ≤ a[i]: popBack; push i; if i≥k−1: out += a[front]</code></pre>',
         [(963, 'sliding window maximum: decreasing deque of indices, the front is the max')]),

        ('Design a data structure (map + linked list)', 'O(1) get / put',
         '<p>Combine a <b>hashmap</b> (key → node) with a <b>linked structure</b> ordered by recency or '
         'frequency, so both lookup and reorder are O(1). Draw the pointer moves before you code.</p>'
         '<pre><code>LRU: map + doubly linked list; get → move node to front; put → insert / update, evict the tail\n'
         'LFU: map + (freq → ordered set) + minFreq; bump freq on access, evict least-freq then least-recent</code></pre>',
         [(961, 'LRU cache: hashmap + doubly linked list; move-to-front on use, evict the LRU tail'),
          (960, 'LFU cache: key→node and freq→LinkedHashSet, updateFreq; evict least-frequent then oldest')]),
    ],
}

GREEDY = {
    'slug': 'greedy',
    'title': 'Greedy Algorithms',
    'blurb': ('Grouped by the technique you reach for, straight from your revise notes. Greedy means: make the '
              '<b>locally best choice, commit, never reconsider</b> — and it is only correct when that local '
              'choice is <b>safe</b>, i.e. an exchange argument shows no better solution is blocked. The craft is '
              'almost entirely in <b>which key you sort by</b>: end time for scheduling, value/weight for '
              'knapsack, deadline or profit for jobs. When the best choice keeps changing as you scan, a '
              '<b>heap</b> keeps it current. Each card has the template and a one-line trigger; click a problem '
              'for the full walkthrough.'),
    'tips': [
        'The whole game is the <b>sort key</b>. Scheduling → sort by <b>end time</b>; knapsack → by '
        '<b>value/weight</b>; jobs → by <b>deadline / profit</b>. Get the key right and the loop is trivial.',
        'Greedy is not always correct. Before trusting it, give a one-line <b>exchange argument</b>: swapping in '
        'the greedy choice never makes the answer worse. If you can’t, suspect <b>DP</b> instead.',
        '“Earliest finishing time wins” is the canonical interval move — it leaves the most room '
        'for everything after it. Take it, then skip everything that overlaps.',
        'When the locally best choice keeps changing as you scan, stash candidates in a <b>heap</b> and pull the '
        'best only when forced (furthest building: min-heap of climbs; refueling: max-heap of tanks passed).',
        'Constraints against <b>both</b> neighbours (Candy) need <b>two sweeps</b>: left→right, then '
        'right→left, taking the max at each index.',
        'For reachability (jump game), track a single number — the <b>farthest index reachable</b> so far '
        '— instead of simulating every individual jump.',
    ],
    'pitfalls': [
        'Sorting by the wrong key: interval selection by <b>start</b> (not end) over-counts; fractional knapsack '
        'by value alone or weight alone misses the <b>ratio</b>.',
        'Assuming greedy solves <b>0/1 knapsack</b> or min-coins with arbitrary denominations — those need '
        '<b>DP</b>. Greedy coins is correct only for a canonical currency system.',
        'Non-overlapping intervals: the answer is <b>removals = n − kept</b>. Count what you keep '
        '(earliest end), don’t try to count removals directly and flip the sign.',
        'Min platforms: sort arrivals and departures <b>separately</b> and sweep with two pointers; comparing '
        '<code>arr[i]</code> with <code>dep[i]</code> of the same train is wrong.',
        'Jump Game II off-by-one: bump the jump count when you reach the <b>end of the current range</b>, not on '
        'every index you step over.',
        'Valid parenthesis with <code>*</code>: a single counter can’t do it — carry a <code>(low, '
        'high)</code> range of possible open counts, clamp <code>low</code> at 0, and fail if <code>high</code> '
        'goes negative.',
        'Lemonade change: always give back the <b>largest</b> bills first (a $10 before two $5s), or you strand '
        'yourself with no small change later.',
    ],
    'sections': [
        ('Interval scheduling — sort, then one sweep', 'earliest end wins',
         '<p>Nearly every interval problem is: sort (by <b>end</b> for selection, by <b>start</b> for merging), '
         'then a single linear pass. Earliest-finish-first is the exchange-argument-safe move for “fit the '
         'most”; counting overlaps gives rooms/platforms.</p>'
         '<pre><code>select (max non-overlap): sort by END;  take if start &gt;= lastEnd; lastEnd = end\n'
         'merge / overlap:          sort by START; if start &lt;= curEnd: curEnd=max(curEnd,end) else close\n'
         'min rooms / platforms:    sort starts &amp; ends; +1 on a start, -1 on an end; track the peak</code></pre>',
         [(549, 'N meetings in one room: sort by end time, greedily take a meeting whose start is after the last end'),
          (709, 'meeting rooms (can attend all?): sort by start, false if any meeting starts before the previous ends'),
          (550, 'non-overlapping intervals: sort by end, keep the earliest-finishing; removals = n − kept'),
          (712, 'merge intervals: sort by start, extend the current interval while they overlap, else start a new one'),
          (546, 'insert interval: copy those before, merge everything overlapping the new one, copy those after'),
          (548, 'min platforms: sort arrivals & departures separately; +1 per arrival, −1 per departure, track the peak')]),

        ('Order by a key — ratio, deadline, service time', 'sort then take',
         '<p>Sort by the quantity that makes the local choice safe, then take in that order: value/weight for '
         'fractional knapsack, profit (into the latest free deadline slot) for jobs, shortest burst for SJF. '
         'Eviction problems pick by a time key too.</p>'
         '<pre><code>fractional knapsack: sort by value/weight desc; take whole items, a fraction of the last\n'
         'job sequencing:      sort by profit desc; place each job in the latest free slot &lt;= its deadline\n'
         'SJF:                 sort by burst time; total waiting = prefix sums of the sorted times</code></pre>',
         [(489, 'fractional knapsack: sort by value/weight, take whole items then a fraction of the last'),
          (547, 'job sequencing: sort by profit desc; put each job in the latest empty slot on or before its deadline'),
          (551, 'shortest job first: serve the shortest burst first; average wait = prefix sums of sorted times'),
          (2859, 'LRU page replacement: on a miss evict the least-recently-used page; a hit moves to most-recent')]),

        ('Allocation & change — give the smallest that fits', 'two sorted pointers',
         '<p>Hand out the smallest resource that does the job so the big ones stay available. Cookies, coins and '
         'change all take the just-enough or largest local choice; Candy needs two sweeps because each child must '
         'beat <b>both</b> neighbours.</p>'
         '<pre><code>assign cookies: sort children &amp; cookies; feed a child when the cookie &gt;= its greed\n'
         'coin change (canonical): take as many of the largest coin &lt;= remaining as possible, then descend\n'
         'candy: start all 1; L-&gt;R if r&gt;l give r=l+1; R-&gt;L if l&gt;r take max(cur, r+1)</code></pre>',
         [(2834, 'assign cookies: sort both; give each child the smallest remaining cookie that meets its greed'),
          (319, 'minimum coins: repeatedly take the largest denomination <= the remaining amount (canonical currency)'),
          (543, 'lemonade change: give change with the largest bills first so small bills stay available'),
          (544, 'candy: two passes, left-to-right then right-to-left, take the max so each child beats both neighbours')]),

        ('Heap-assisted greedy — defer the choice', 'pick the best so far, later',
         '<p>When the best choice depends on what you have already seen, don’t commit early — stash the '
         'options in a heap and pull the best one the moment you are forced to. Both classics spend a scarce '
         'resource on the biggest need. (Both live in your revise doc but not the repo sheet, so they link out.)</p>'
         '<pre><code>refuel: drive on; push each station’s fuel to a MAX-heap; out of gas -&gt; pop the biggest, ++stops\n'
         'furthest building: push each positive climb to a MIN-heap of size #ladders; the overflow (smallest climb)\n'
         '                   is paid in bricks; stop when bricks run out</code></pre>',
         [{'title': 'Minimum Number of Refueling Stops', 'site': 'LeetCode',
           'link': 'https://leetcode.com/problems/minimum-number-of-refueling-stops/',
           'cue': 'drive as far as you can; when out of fuel, greedily burn the largest tank you have already passed (max-heap)'},
          {'title': 'Furthest Building You Can Reach', 'site': 'LeetCode',
           'link': 'https://leetcode.com/problems/furthest-building-you-can-reach/',
           'cue': 'spend ladders on the biggest climbs (min-heap); pay the smallest overflow climb with bricks, stop when bricks run out'}]),

        ('Reach & jump — track the farthest', 'one running bound',
         '<p>Reachability greedily tracks a single frontier — the farthest index you can reach — rather '
         'than trying each jump. The parenthesis checker is the same idea on a count: keep the range of possible '
         'open brackets.</p>'
         '<pre><code>jump I:  farthest = max(farthest, i + a[i]); if i &gt; farthest: unreachable\n'
         'jump II: at the range end (i == curEnd): ++jumps; curEnd = farthest\n'
         'valid (*) : low/high open count; “*” -&gt; low--, high++; low=max(low,0); fail if high &lt; 0</code></pre>',
         [(542, 'jump game I: track the farthest reachable index; stuck the moment your position passes it'),
          (595, 'jump game II: BFS by ranges — bump the jump count each time you exhaust the current reach'),
          (545, 'valid parenthesis checker: carry a low/high open-bracket range for "*"; ok if low can return to 0')]),
    ],
}

GUIDES = [TREES, GRAPHS, ARRAYS, STACKS, BACKTRACKING, DP, GREEDY, BINARY_SEARCH]


FM_RE = re.compile(r'^---\n(.*?)\n---\n', re.S)
_LINKS = {}
def article_links(pid):
    """Practice links from the article's own front matter (p/<id>.md is the source of truth) —
    the same leetcode / gfg / practice fields the main sheet's "Problem link" column uses."""
    if pid in _LINKS:
        return _LINKS[pid]
    out = {}
    path = os.path.join(ROOT, 'p', f'{pid}.md')
    if os.path.exists(path):
        m = FM_RE.match(open(path, encoding='utf-8').read())
        fm = m.group(1) if m else ''
        for k in ('leetcode', 'gfg', 'practice'):
            mm = re.search(rf'^{k}:\s*(\S+)', fm, re.M)
            if mm:
                out[k] = mm.group(1)
        mm = re.search(r'^practice_site:\s*"?([^"\n]+?)"?\s*$', fm, re.M)
        if mm:
            out['practice_site'] = mm.group(1)
        if re.search(r'^leetcode_premium:\s*true', fm, re.M):
            out['premium'] = True
    _LINKS[pid] = out
    return out


def link_cell(l):
    """The Problem link cell: LeetCode and/or GFG (or another judge via practice:), linking out to
    the actual problem. Mirrors the main sheet's Problem link column so styling stays consistent."""
    e = html.escape
    parts = []
    if l.get('leetcode'):
        lock = ' \U0001F512' if l.get('premium') else ''
        title = ' title="LeetCode Premium problem"' if l.get('premium') else ''
        parts.append(f'<a href="{e(l["leetcode"])}" target="_blank" rel="noopener"{title}>LeetCode{lock} ↗</a>')
    if l.get('gfg'):
        parts.append(f'<a href="{e(l["gfg"])}" target="_blank" rel="noopener">GFG ↗</a>')
    if l.get('practice'):
        parts.append(f'<a href="{e(l["practice"])}" target="_blank" rel="noopener">{e(l.get("practice_site") or "Practice")} ↗</a>')
    return ' · '.join(parts) if parts else '<span class="none" title="No external problem for this row (theory, or no judge hosts it)">—</span>'


def badge(p):
    d = p['difficulty']
    return f'<span class="badge badge-{d.lower()}">{d}</span>'


def tick(pid):
    if pid not in SOLVED:
        return '<td class="done-cell"></td>'
    title = html.escape('Solved on ' + ', '.join(SOLVED_ON.get(pid, ['your judges'])))
    return f'<td class="done-cell" title="{title}">✓</td>'


def entry_id(e):
    """A section entry is either a repo (id, cue) tuple or an external {title, link, site, cue} dict."""
    return e[0] if isinstance(e, tuple) else None


def ext_row(e):
    """A problem that is in the user's revise doc but NOT in the sheet: linked to its judge, no article, no tick."""
    site = html.escape(e.get('site', 'external'))
    link = html.escape(e['link'])
    return (f'<tr class="ext"><td>—</td>'
            f'<td><a href="{link}" target="_blank" rel="noopener">{html.escape(e["title"])} ↗</a></td>'
            f'<td></td>'
            f'<td class="plink"><a href="{link}" target="_blank" rel="noopener">{site} ↗</a></td>'
            f'<td class="done-cell"></td>'
            f'<td class="cue">{html.escape(e["cue"])} <span class="ext-tag">({site}, not in the sheet)</span></td></tr>')


def row(e):
    return ext_row(e) if isinstance(e, dict) else problem_row(*e)


def problem_row(pid, cue):
    p = PROB.get(pid)
    if not p:
        return f'<tr><td>{pid}</td><td colspan="5"><em>missing id {pid}</em></td></tr>'
    link = f'{{{{ "/p/{pid}.html" | relative_url }}}}'
    title = html.escape(p['title'])
    return (f'<tr{" class=done" if pid in SOLVED else ""}><td>{pid}</td>'
            f'<td><a href="{link}">{title}</a></td><td>{badge(p)}</td>'
            f'<td class="plink">{link_cell(article_links(pid))}</td>{tick(pid)}'
            f'<td class="cue">{html.escape(cue)}</td></tr>')


def render(guide):
    done = sum(1 for s in guide['sections'] for e in s[3] if entry_id(e) in SOLVED)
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
                   '<th class="plink">Problem link</th>'
                   '<th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>')
        out += [row(e) for e in probs]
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
        done = sum(1 for s in g['sections'] for e in s[3] if entry_id(e) in SOLVED)
        out.append(f'<li><a href="{{{{ "/revise/{g["slug"]}.html" | relative_url }}}}">{html.escape(g["title"])}</a>'
                   f'<span class="count">{len(g["sections"])} patterns · {total} problems · {done} solved</span></li>')
    out += ['</ul>']
    return '\n'.join(out) + '\n'


def main():
    os.makedirs(os.path.join(ROOT, 'revise'), exist_ok=True)
    unknown = [entry_id(e) for g in GUIDES for s in g['sections'] for e in s[3]
               if entry_id(e) is not None and entry_id(e) not in PROB]
    if unknown:
        print('WARNING unknown ids:', unknown)
    for g in GUIDES:
        open(os.path.join(ROOT, 'revise', f'{g["slug"]}.md'), 'w', encoding='utf-8').write(render(g))
    open(os.path.join(ROOT, 'revise', 'index.md'), 'w', encoding='utf-8').write(render_index())
    print(f'revise: {len(GUIDES)} guide(s),', ', '.join(f'{g["slug"]} ({sum(len(s[3]) for s in g["sections"])} problems)' for g in GUIDES))


if __name__ == '__main__':
    main()
