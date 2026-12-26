---
title: "Revise: Graphs"
description: "Pattern-first revision guide for Graphs from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Graphs</span></p>
<h1>Revise — Graphs</h1>
<p class="revise-blurb">Grouped by the technique, following the graph section of your revise doc. Almost everything is <b>BFS or DFS over an adjacency list with a visited set</b>; the rest is choosing the right specialised algorithm. Pick the shortest-path algorithm by the <b>weights</b>, reach for <b>DSU</b> when you keep merging groups, and <b>topological sort</b> when a DAG has ordering or dependencies.</p>
<p class="revise-stat">51 problems across 10 patterns · 35 solved.</p>
<p class="revise-fund"><b>Fundamentals first:</b> <a href="{{ "/p/1222.html" | relative_url }}">Introduction to Graph</a> · <a href="{{ "/p/2828.html" | relative_url }}">Why priority Queue is used in Djisktra&#x27;s Algorithm</a> · <a href="{{ "/p/1221.html" | relative_url }}">MST theory</a>.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">Represent &amp; traverse (BFS / DFS)</a> <span class="glance-tag">the alphabet</span> <span class="glance-n">4</span></li>
<li><a href="#pat-2">Grid / graph components (flood fill family)</a> <span class="glance-tag">count the blobs</span> <span class="glance-n">8</span></li>
<li><a href="#pat-3">Unit-weight / multi-source BFS</a> <span class="glance-tag">BFS = shortest steps</span> <span class="glance-n">7</span></li>
<li><a href="#pat-4">Cycle detection</a> <span class="glance-tag">back-edge found</span> <span class="glance-n">4</span></li>
<li><a href="#pat-5">Topological sort (DAG order)</a> <span class="glance-tag">order a DAG</span> <span class="glance-n">5</span></li>
<li><a href="#pat-6">Bipartite / 2-colouring</a> <span class="glance-tag">two colours</span> <span class="glance-n">1</span></li>
<li><a href="#pat-7">Weighted shortest path</a> <span class="glance-tag">pick by the weights</span> <span class="glance-n">10</span></li>
<li><a href="#pat-8">Minimum spanning tree</a> <span class="glance-tag">cheapest connecting tree</span> <span class="glance-n">3</span></li>
<li><a href="#pat-9">Disjoint Set Union (union-find)</a> <span class="glance-tag">same group?</span> <span class="glance-n">6</span></li>
<li><a href="#pat-10">Advanced (Tarjan / Kosaraju)</a> <span class="glance-tag">low-link &amp; SCC</span> <span class="glance-n">3</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>Build the <b>adjacency list</b> first (node → neighbours). Most problems are just a traversal on it.</li>
<li>Always carry a <code>visited[]</code>. In BFS mark a node visited when you <b>enqueue</b> it, not when you pop it, or it gets queued many times.</li>
<li><b>BFS</b> for fewest edges / unit weights / multi-source; <b>DFS</b> for components, cycles, topo sort, and “explore fully”.</li>
<li>A <b>grid is a graph</b>: a cell’s neighbours are its 4 (or 8) sides — reuse the same BFS/DFS.</li>
<li>Pick the shortest-path algo by the weights: unit → <b>BFS</b>; non-negative → <b>Dijkstra</b>; negatives or “at most K stops” → <b>Bellman-Ford</b>; all pairs → <b>Floyd-Warshall</b>; DAG → <b>topo + relax</b>.</li>
<li>Keep merging things and asking “same group?” → <b>DSU</b>. Ordering/dependencies on a DAG → <b>topological sort</b>.</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>No <code>visited[]</code> → infinite loop on an undirected graph, or endless re-processing.</li>
<li>Undirected cycle: skip the <b>parent</b>, not every visited node — the edge back to the parent is not a cycle.</li>
<li>Directed cycle: a plain <code>visited[]</code> is <b>not</b> enough. You need a separate recursion-stack flag (<code>pathVisited</code>); a node seen in an earlier DFS path is fine.</li>
<li>Dijkstra with <b>negative</b> weights is wrong — it can finalise a node too early. Use Bellman-Ford.</li>
<li>Dijkstra: when you pop a node, <b>skip it if its distance is stale</b> (<code>d &gt; dist[u]</code>) rather than keeping a visited[], or you process stale duplicates.</li>
<li>Multi-source BFS: push <b>all</b> sources into the queue before you start, don't BFS them one at a time.</li>
<li>Topo sort only exists for a <b>DAG</b>: if Kahn’s processes fewer than V nodes, there is a cycle.</li>
<li>Grid: check row/col bounds <b>before</b> recursing, and mind 4 vs 8 directions — islands are 4-directional.</li>
<li>DSU without <b>both</b> path compression and union by rank/size degrades to O(n) per operation.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. Represent &amp; traverse (BFS / DFS)<span class="pat-tag">the alphabet</span></h2>
<div class="pat-key"><p>Store the graph as an adjacency list, then walk it. BFS = queue (shortest in edges); DFS = recursion or stack (go deep).</p><pre><code>BFS: q=[src]; visited[src]=1; while q: u=q.pop(0); for v in adj[u]: if !visited[v]: visited[v]=1; q.add(v)
DFS(u): visited[u]=1; for v in adj[u]: if !visited[v]: DFS(v)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>2870</td><td><a href="{{ "/p/2870.html" | relative_url }}">Graph Representation | C++</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">build the adjacency list from the edge list</td></tr>
<tr class=done><td>529</td><td><a href="{{ "/p/529.html" | relative_url }}">Traversal Techniques</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">BFS order: queue, mark visited on enqueue</td></tr>
<tr class=done><td>2831</td><td><a href="{{ "/p/2831.html" | relative_url }}">DFS</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">DFS order: recurse into each unvisited neighbour</td></tr>
<tr><td>188</td><td><a href="{{ "/p/188.html" | relative_url }}">Clone Graph</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">clone graph: BFS/DFS plus a map old → new node</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. Grid / graph components (flood fill family)<span class="pat-tag">count the blobs</span></h2>
<div class="pat-key"><p>Every unvisited cell or node starts a new DFS/BFS that floods its whole region. Count regions, or recolour them. Border-first variants flip whatever the border cannot reach.</p></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>535</td><td><a href="{{ "/p/535.html" | relative_url }}">Number of provinces</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">provinces: DFS from each unvisited node, count components</td></tr>
<tr><td>528</td><td><a href="{{ "/p/528.html" | relative_url }}">Connected Components</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">connected components: count components in an edge list</td></tr>
<tr class=done><td>531</td><td><a href="{{ "/p/531.html" | relative_url }}">Flood fill algorithm</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">flood fill: recolour the 4-connected region</td></tr>
<tr class=done><td>2833</td><td><a href="{{ "/p/2833.html" | relative_url }}">Number of islands(Do in Grid and Graph Both)</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">number of islands: count 4-connected “1” regions</td></tr>
<tr class=done><td>534</td><td><a href="{{ "/p/534.html" | relative_url }}">Number of islands</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">distinct islands: normalise each shape, count unique</td></tr>
<tr class=done><td>537</td><td><a href="{{ "/p/537.html" | relative_url }}">Surrounded Regions</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">surrounded regions: DFS from border O’s, flip the rest</td></tr>
<tr class=done><td>533</td><td><a href="{{ "/p/533.html" | relative_url }}">Number of enclaves</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">number of enclaves: flood from border land, count what is left</td></tr>
<tr><td>512</td><td><a href="{{ "/p/512.html" | relative_url }}">Making a large island</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">making a large island: size each island, try flipping each 0</td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. Unit-weight / multi-source BFS<span class="pat-tag">BFS = shortest steps</span></h2>
<div class="pat-key"><p>When every edge costs 1, plain BFS gives the shortest distance. Push <b>all</b> sources at once for multi-source problems; the level number is the answer.</p></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>536</td><td><a href="{{ "/p/536.html" | relative_url }}">Rotten Oranges</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">rotten oranges: multi-source BFS, count levels</td></tr>
<tr class=done><td>530</td><td><a href="{{ "/p/530.html" | relative_url }}">Distance of nearest cell having one</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">nearest 1 (01-matrix): multi-source BFS from every 1</td></tr>
<tr class=done><td>508</td><td><a href="{{ "/p/508.html" | relative_url }}">Shortest path in undirected graph with unit weights</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">shortest path, unit weights: plain BFS distance</td></tr>
<tr class=done><td>527</td><td><a href="{{ "/p/527.html" | relative_url }}">Shortest Distance in a Binary Maze</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">shortest path in a binary maze: BFS, stop at the target</td></tr>
<tr class=done><td>509</td><td><a href="{{ "/p/509.html" | relative_url }}">Word ladder I</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">word ladder I: BFS over words differing by one letter</td></tr>
<tr><td>510</td><td><a href="{{ "/p/510.html" | relative_url }}">Word ladder II</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">word ladder II: BFS with parent links, rebuild all paths</td></tr>
<tr class=done><td>2403</td><td><a href="{{ "/p/2403.html" | relative_url }}">Pacific Atlantic Water Flow</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">pacific atlantic: BFS/DFS from each ocean border, intersect</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. Cycle detection<span class="pat-tag">back-edge found</span></h2>
<div class="pat-key"><p>Undirected: a visited neighbour that is not your parent is a cycle. Directed: a node still on the current DFS recursion stack is a cycle.</p><pre><code>undirected: visit(u,parent); if visited[v] && v!=parent -> cycle
directed:   pathVisited[u]=1; if pathVisited[v] -> cycle; pathVisited[u]=0 on exit</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>501</td><td><a href="{{ "/p/501.html" | relative_url }}">Detect a cycle in an undirected graph</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">undirected: visited + parent</td></tr>
<tr class=done><td>500</td><td><a href="{{ "/p/500.html" | relative_url }}">Detect a cycle in a directed graph</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">directed: DFS recursion-stack flag</td></tr>
<tr><td>506</td><td><a href="{{ "/p/506.html" | relative_url }}">Find eventual safe states</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">eventual safe states: nodes not leading into any cycle</td></tr>
<tr class=done><td>495</td><td><a href="{{ "/p/495.html" | relative_url }}">Graph Valid Tree</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">graph valid tree: connected and exactly V−1 edges</td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. Topological sort (DAG order)<span class="pat-tag">order a DAG</span></h2>
<div class="pat-key"><p>Only for DAGs. Kahn: repeatedly take indegree-0 nodes (BFS). DFS: push a node on exit, reverse the stack. A leftover node means a cycle.</p><pre><code>Kahn: queue all indegree==0; pop u -> order; for v in adj[u]: if --indeg[v]==0: queue v</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>502</td><td><a href="{{ "/p/502.html" | relative_url }}">Topological sort or Kahn&#x27;s algorithm</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">Kahn’s algorithm: indegree-0 queue (BFS)</td></tr>
<tr class=done><td>2821</td><td><a href="{{ "/p/2821.html" | relative_url }}">Topological Sort DFS</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">topo via DFS: push on exit, reverse</td></tr>
<tr class=done><td>504</td><td><a href="{{ "/p/504.html" | relative_url }}">Course Schedule I</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">course schedule I: an order exists iff no cycle</td></tr>
<tr class=done><td>505</td><td><a href="{{ "/p/505.html" | relative_url }}">Course Schedule II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">course schedule II: return the topo order</td></tr>
<tr><td>503</td><td><a href="{{ "/p/503.html" | relative_url }}">Alien Dictionary</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">alien dictionary: derive edges from adjacent words, then topo</td></tr>
</tbody></table></section>
<section class="pat" id="pat-6">
<h2>6. Bipartite / 2-colouring<span class="pat-tag">two colours</span></h2>
<div class="pat-key"><p>Colour with two colours by BFS/DFS; a neighbour that already has your colour means it is not bipartite (there is an odd cycle).</p></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2813</td><td><a href="{{ "/p/2813.html" | relative_url }}">Bipartite Graph (DFS)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">two-colour via BFS/DFS, conflict → not bipartite</td></tr>
</tbody></table></section>
<section class="pat" id="pat-7">
<h2>7. Weighted shortest path<span class="pat-tag">pick by the weights</span></h2>
<div class="pat-key"><p>Unit weights use BFS (above). Otherwise: Dijkstra for non-negative, Bellman-Ford for negatives or a stop limit, Floyd-Warshall for all pairs, topo-relax for a DAG.</p><pre><code>Dijkstra: PQ by dist; pop u (skip if d&gt;dist[u]); relax dist[v]=min(dist[v], d+w)
Bellman-Ford: relax every edge V-1 times; a V-th improvement = negative cycle</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>507</td><td><a href="{{ "/p/507.html" | relative_url }}">Shortest path in DAG</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">shortest path in a DAG: topo order, then relax</td></tr>
<tr class=done><td>2827</td><td><a href="{{ "/p/2827.html" | relative_url }}">Djisktra&#x27;s Algorithm</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">Dijkstra: PQ by distance, non-negative weights</td></tr>
<tr class=done><td>525</td><td><a href="{{ "/p/525.html" | relative_url }}">Path with minimum effort</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">path with minimum effort: Dijkstra minimising the max edge</td></tr>
<tr><td>764</td><td><a href="{{ "/p/764.html" | relative_url }}">Network Delay Time</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">network delay time: Dijkstra, take the farthest</td></tr>
<tr><td>524</td><td><a href="{{ "/p/524.html" | relative_url }}">Number of ways to arrive at destination</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">number of ways to arrive: Dijkstra carrying a path count</td></tr>
<tr><td>523</td><td><a href="{{ "/p/523.html" | relative_url }}">Minimum multiplications to reach end</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">minimum multiplications: BFS/Dijkstra over number states</td></tr>
<tr class=done><td>519</td><td><a href="{{ "/p/519.html" | relative_url }}">Cheapest flight within K stops</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">cheapest flights within K stops: Bellman-Ford capped at K+1</td></tr>
<tr class=done><td>2826</td><td><a href="{{ "/p/2826.html" | relative_url }}">Bellman Ford Algorithm</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">Bellman-Ford: relax V−1 times; detect negative cycle</td></tr>
<tr class=done><td>522</td><td><a href="{{ "/p/522.html" | relative_url }}">Floyd warshall algorithm</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">Floyd-Warshall: all pairs, relax through every k</td></tr>
<tr><td>521</td><td><a href="{{ "/p/521.html" | relative_url }}">Find the city with the smallest number of neighbors</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">city with fewest neighbours: Floyd-Warshall then count</td></tr>
</tbody></table></section>
<section class="pat" id="pat-8">
<h2>8. Minimum spanning tree<span class="pat-tag">cheapest connecting tree</span></h2>
<div class="pat-key"><p>Connect all nodes with V−1 edges of minimum total weight. Prim grows from a node with a PQ; Kruskal sorts edges and unions endpoints with DSU, skipping cycles.</p></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2825</td><td><a href="{{ "/p/2825.html" | relative_url }}">Prim&#x27;s Algorithm</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">Prim’s: grow the tree with a PQ of boundary edges</td></tr>
<tr class=done><td>2823</td><td><a href="{{ "/p/2823.html" | relative_url }}">MST using Kruskal&#x27;s Algo</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">Kruskal’s: sort edges, union endpoints, skip cycles</td></tr>
<tr class=done><td>517</td><td><a href="{{ "/p/517.html" | relative_url }}">Find the MST weight</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">MST weight: run Prim or Kruskal, sum the chosen edges</td></tr>
</tbody></table></section>
<section class="pat" id="pat-9">
<h2>9. Disjoint Set Union (union-find)<span class="pat-tag">same group?</span></h2>
<div class="pat-key"><p>find with path compression + union by rank/size gives near-O(1) “are these in the same component?”. Reach for it whenever you keep merging things.</p><pre><code>find(x): if p[x]!=x: p[x]=find(p[x]); return p[x]
union(a,b): attach smaller root under larger</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>516</td><td><a href="{{ "/p/516.html" | relative_url }}">Disjoint Set</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">DSU: find (path compression) + union (rank/size)</td></tr>
<tr class=done><td>515</td><td><a href="{{ "/p/515.html" | relative_url }}">Number of operations to make network connected</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">network connected: (components − 1) spare cables needed</td></tr>
<tr class=done><td>511</td><td><a href="{{ "/p/511.html" | relative_url }}">Accounts merge</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">accounts merge: union accounts sharing an email</td></tr>
<tr><td>513</td><td><a href="{{ "/p/513.html" | relative_url }}">Most stones removed with same row or column</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">most stones removed: a component collapses to one stone</td></tr>
<tr><td>514</td><td><a href="{{ "/p/514.html" | relative_url }}">Number of islands II</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">number of islands II: union each added cell, track count</td></tr>
<tr class=done><td>1006</td><td><a href="{{ "/p/1006.html" | relative_url }}">Swim in Rising Water</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">swim in rising water: union cells by rising time (or Dijkstra)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-10">
<h2>10. Advanced (Tarjan / Kosaraju)<span class="pat-tag">low-link &amp; SCC</span></h2>
<div class="pat-key"><p>Discovery/low times (Tarjan) find bridges and articulation points; two DFS passes on the transpose (Kosaraju) find strongly connected components.</p></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>496</td><td><a href="{{ "/p/496.html" | relative_url }}">Articulation point in graph</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">articulation points: Tarjan, removal disconnects the graph</td></tr>
<tr><td>497</td><td><a href="{{ "/p/497.html" | relative_url }}">Bridges in graph</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">bridges: Tarjan, an edge with low[v] &gt; disc[u]</td></tr>
<tr><td>498</td><td><a href="{{ "/p/498.html" | relative_url }}">Kosaraju&#x27;s algorithm</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">Kosaraju’s SCC: order by finish time, DFS the transpose</td></tr>
</tbody></table></section>
