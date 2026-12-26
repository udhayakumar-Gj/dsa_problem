---
title: "Revise: Binary Trees + BST"
description: "Pattern-first revision guide for Binary Trees + BST from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Binary Trees + BST</span></p>
<h1>Revise — Binary Trees + BST</h1>
<p class="revise-blurb">Grouped by the technique you reach for, not by difficulty. Two ideas carry almost all of it. (1) Every tree problem is one recursion where you choose <b>what to return to the parent</b> and <b>when you touch the node</b> (pre / in / post). (2) A BST adds two superpowers: <b>compare and walk one side</b>, and <b>inorder is sorted</b>. Each card has the template and a one-line trigger; click a problem for the full walkthrough.</p>
<p class="revise-stat">54 problems across 11 patterns · 42 solved.</p>
<p class="revise-fund"><b>Fundamentals first:</b> <a href="{{ "/p/2865.html" | relative_url }}">Introduction to Trees</a> · <a href="{{ "/p/2864.html" | relative_url }}">Binary Tree Representation in Java</a> · <a href="{{ "/p/1153.html" | relative_url }}">Introduction to BST</a> · <a href="{{ "/p/111.html" | relative_url }}">Requirements needed to construct a unique BT</a>.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">Traversals — the four orders</a> <span class="glance-tag">the alphabet</span> <span class="glance-n">11</span></li>
<li><a href="#pat-2">Bottom-up postorder — the &quot;height&quot; family</a> <span class="glance-tag">the #1 pattern</span> <span class="glance-n">6</span></li>
<li><a href="#pat-3">Path &amp; ancestor — carry a path, or a parent map</a> <span class="glance-tag">top-down / LCA</span> <span class="glance-n">4</span></li>
<li><a href="#pat-4">Compare two trees — recurse both in lockstep</a> <span class="glance-tag">two-pointer on trees</span> <span class="glance-n">3</span></li>
<li><a href="#pat-5">Views &amp; level-order with position</a> <span class="glance-tag">BFS + a coordinate</span> <span class="glance-n">7</span></li>
<li><a href="#pat-6">Build / construct</a> <span class="glance-tag">root then split</span> <span class="glance-n">3</span></li>
<li><a href="#pat-7">Restructure pointers in place</a> <span class="glance-tag">rewire L / R</span> <span class="glance-n">3</span></li>
<li><a href="#pat-8">Serialize / deserialize</a> <span class="glance-tag">tree ↔ string</span> <span class="glance-n">1</span></li>
<li><a href="#pat-9">BST — search &amp; LCA (walk one side)</a> <span class="glance-tag">BST superpower #1</span> <span class="glance-n">8</span></li>
<li><a href="#pat-10">BST — kth &amp; validate (inorder is sorted)</a> <span class="glance-tag">BST superpower #2</span> <span class="glance-n">6</span></li>
<li><a href="#pat-11">BST ↔ tree bridge</a> <span class="glance-tag">reuse the postorder template</span> <span class="glance-n">2</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>Pick the traversal from the data flow: need results from the children first? <b>postorder</b> (bottom-up). Passing context down, like a valid range or a path? <b>preorder</b> (top-down).</li>
<li>Before coding, write two lines: what <code>f(node)</code> <b>returns</b>, and what the <b>null base case</b> returns. Everything else follows.</li>
<li>Keep the answer in <b>one global</b> and return the recurrence value to the parent. Don't force both into the return type; use a field or a tiny holder class.</li>
<li>BST? Always ask “can I use the order?” — compare to walk <b>one</b> side (O(h)), or do an <b>inorder</b> to get a sorted stream.</li>
<li>Position matters (views, width, vertical, zig-zag) → <b>BFS with a queue</b> carrying a horizontal distance, level, or index.</li>
<li>Dry-run a 3-node tree through the base case and the combine step before you trust the recursion.</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>Forgetting the <code>null</code> base case → NullPointerException. Decide its value up front (0 for height, a neutral true/0 for checks).</li>
<li>Height off-by-one: fix a <b>nodes-vs-edges</b> convention once and keep it. <b>Diameter</b> counts edges, so it is <code>L + R</code>, not <code>L + R + 1</code>.</li>
<li>Max path sum: clamp negative children with <code>max(0, child)</code>; the value that <b>turns</b> at a node <code>node+L+R</code> updates the answer but you <b>return</b> <code>node+max(L,R)</code>.</li>
<li>Diameter / balanced by calling <code>height()</code> at every node is O(n²). Compute height <b>once</b> bottom-up and update the answer inside that same pass.</li>
<li>Validate BST: comparing only parent vs child is wrong. Carry a <code>(low, high)</code> range down (use <code>long</code> bounds for MIN/MAX values), or track the inorder <b>prev</b>. Mind strict <code>&lt;</code>.</li>
<li>BST delete with two children: replace the node with its <b>inorder successor</b> (leftmost of the right subtree), then delete that successor.</li>
<li>Build from traversals: index the inorder with a <b>HashMap</b> or it becomes O(n²); pass the exact subarray bounds to each side.</li>
<li>Morris traversal: <b>restore the thread</b> (<code>right = null</code>) after using it, or you corrupt the tree and loop forever.</li>
<li>Serialize must record the <b>nulls</b> or the shape is ambiguous; deserialize by reading tokens in the same order you wrote them.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. Traversals — the four orders<span class="pat-tag">the alphabet</span></h2>
<div class="pat-key"><p>Order = when you visit the node relative to its children. Recursive is the default; know the iterative stack versions and the O(1)-space Morris for interviews.</p><pre><code>pre(n):  visit(n); pre(L); pre(R)
in(n):   in(L);  visit(n); in(R)   // BST: gives sorted order
post(n): post(L); post(R); visit(n)
level:   queue; pop, visit, push L then R   // BFS, one list per level</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>134</td><td><a href="{{ "/p/134.html" | relative_url }}">Level Order Traversal</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">BFS with a queue, one list per level</td></tr>
<tr class=done><td>137</td><td><a href="{{ "/p/137.html" | relative_url }}">Preorder Traversal</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">recursive node → left → right</td></tr>
<tr class=done><td>2785</td><td><a href="{{ "/p/2785.html" | relative_url }}">Inorder Traversal of Binary Tree</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">recursive left → node → right</td></tr>
<tr class=done><td>135</td><td><a href="{{ "/p/135.html" | relative_url }}">Postorder Traversal</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">recursive left → right → node</td></tr>
<tr><td>136</td><td><a href="{{ "/p/136.html" | relative_url }}">Pre, Post, Inorder in one traversal</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">all three orders filled in a single recursion</td></tr>
<tr class=done><td>2872</td><td><a href="{{ "/p/2872.html" | relative_url }}">Iterative Preorder Traversal of Binary Tree</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">iterative preorder: stack, push right then left</td></tr>
<tr class=done><td>2786</td><td><a href="{{ "/p/2786.html" | relative_url }}">Iterative Inorder Traversal of Binary Tree</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">iterative inorder: go left pushing, pop + visit, go right</td></tr>
<tr class=done><td>2787</td><td><a href="{{ "/p/2787.html" | relative_url }}">Post-order Traversal of Binary Tree using 1 stack</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">iterative postorder with one stack + last-visited pointer</td></tr>
<tr class=done><td>2788</td><td><a href="{{ "/p/2788.html" | relative_url }}">Post-order Traversal of Binary Tree using 2 stack</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">iterative postorder with two stacks (reverse of modified preorder)</td></tr>
<tr class=done><td>2791</td><td><a href="{{ "/p/2791.html" | relative_url }}">Morris Preorder Traversal of a Binary Tree</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">Morris preorder: O(1) space, thread the predecessor</td></tr>
<tr class=done><td>2792</td><td><a href="{{ "/p/2792.html" | relative_url }}">Morris Inorder Traversal of a Binary Tree</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">Morris inorder: O(1) space, visit when you unthread</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. Bottom-up postorder — the &quot;height&quot; family<span class="pat-tag">the #1 pattern</span></h2>
<div class="pat-key"><p>The single highest-value tree template. The function returns a value up to the parent while a global tracks the answer. Learn it once and six problems fall out.</p><pre><code>int f(node):
  if node == null: return 0
  L = f(node.left); R = f(node.right)
  ans = combine(ans, L, R, node)   // update the global here
  return 1 + max(L, R)             // hand the parent your height</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>131</td><td><a href="{{ "/p/131.html" | relative_url }}">Maximum Depth in BT</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">return 1 + max(L, R)</td></tr>
<tr class=done><td>130</td><td><a href="{{ "/p/130.html" | relative_url }}">Diameter of Binary Tree</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">diameter: ans = max(ans, L + R); return height</td></tr>
<tr class=done><td>127</td><td><a href="{{ "/p/127.html" | relative_url }}">Check for balanced binary tree</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">balanced: if |L − R| &gt; 1 flag false; return height</td></tr>
<tr class=done><td>132</td><td><a href="{{ "/p/132.html" | relative_url }}">Maximum path sum</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">max path sum: L=max(0,L), R=max(0,R); ans=max(ans, node+L+R); return node+max(L,R)</td></tr>
<tr class=done><td>185</td><td><a href="{{ "/p/185.html" | relative_url }}">Children Sum Property in Binary Tree</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">children-sum: verify node.val == L + R bottom-up</td></tr>
<tr><td>117</td><td><a href="{{ "/p/117.html" | relative_url }}">Count total nodes in a complete BT</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">count nodes in a complete tree: equal left/right height → 2^h−1, else recurse</td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. Path &amp; ancestor — carry a path, or a parent map<span class="pat-tag">top-down / LCA</span></h2>
<div class="pat-key"><p>Either push the node onto a path and backtrack on the way up, or build parent pointers with one BFS and then BFS outward. LCA is the odd one: it bubbles up the first node where the two targets split.</p><pre><code>LCA(node, p, q):
  if node == null or node == p or node == q: return node
  l = LCA(left); r = LCA(right)
  if l and r: return node   // split point
  return l != null ? l : r</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>122</td><td><a href="{{ "/p/122.html" | relative_url }}">Print root to leaf path in BT</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">root-to-leaf: add node to path, recurse, remove on return</td></tr>
<tr class=done><td>118</td><td><a href="{{ "/p/118.html" | relative_url }}">LCA in BT</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">LCA in a tree: the node where p and q come from different sides</td></tr>
<tr class=done><td>121</td><td><a href="{{ "/p/121.html" | relative_url }}">Print all nodes at a distance of K in BT</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">nodes at distance K: parent map (BFS), then BFS K levels from the target</td></tr>
<tr><td>120</td><td><a href="{{ "/p/120.html" | relative_url }}">Minimum time taken to burn the BT from a given Node</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">burn the tree: same parent-map BFS, count levels to the farthest node</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. Compare two trees — recurse both in lockstep<span class="pat-tag">two-pointer on trees</span></h2>
<div class="pat-key"><p>Walk both trees at once. Both null is fine, exactly one null fails, otherwise values match and the children match — mirrored for symmetry.</p><pre><code>same(a, b):  a==null && b==null -> true;  a==null || b==null -> false
             a.val==b.val && same(a.L,b.L) && same(a.R,b.R)
symmetric:   mirror(a.L,b.R) && mirror(a.R,b.L)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>129</td><td><a href="{{ "/p/129.html" | relative_url }}">Check if two trees are identical or not</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">identical: value equal and both subtrees same</td></tr>
<tr class=done><td>2784</td><td><a href="{{ "/p/2784.html" | relative_url }}">Symmetric Binary Tree</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">symmetric: compare left-subtree against mirrored right-subtree</td></tr>
<tr><td>2408</td><td><a href="{{ "/p/2408.html" | relative_url }}">Subtree of Another Tree</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">subtree: run same() at every node (or serialize + substring)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. Views &amp; level-order with position<span class="pat-tag">BFS + a coordinate</span></h2>
<div class="pat-key"><p>Level-order BFS carrying a horizontal distance (hd) or a level index. First or last node per level, or per hd, gives the view.</p><pre><code>queue of (node, hd); for top/bottom keep a map hd -> node
top view  = first node seen at each hd
bottom view = last node seen at each hd</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2782</td><td><a href="{{ "/p/2782.html" | relative_url }}">Right/Left View of Binary Tree</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">left / right view: first / last node of each level</td></tr>
<tr class=done><td>124</td><td><a href="{{ "/p/124.html" | relative_url }}">Top View of BT</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">top view: first node seen per horizontal distance</td></tr>
<tr class=done><td>115</td><td><a href="{{ "/p/115.html" | relative_url }}">Bottom view of BT</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">bottom view: last node seen per horizontal distance</td></tr>
<tr class=done><td>125</td><td><a href="{{ "/p/125.html" | relative_url }}">Vertical Order Traversal</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">vertical order: map hd → level → nodes, output sorted</td></tr>
<tr class=done><td>126</td><td><a href="{{ "/p/126.html" | relative_url }}">Zig Zag or Spiral Traversal</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">zig-zag: level-order, flip direction each level</td></tr>
<tr class=done><td>116</td><td><a href="{{ "/p/116.html" | relative_url }}">Boundary Traversal</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">boundary: left edge + leaves + reversed right edge</td></tr>
<tr class=done><td>119</td><td><a href="{{ "/p/119.html" | relative_url }}">Maximum Width of BT</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">max width: number nodes 2i / 2i+1, width = last − first + 1</td></tr>
</tbody></table></section>
<section class="pat" id="pat-6">
<h2>6. Build / construct<span class="pat-tag">root then split</span></h2>
<div class="pat-key"><p>A traversal array names the root; the inorder index tells you how many nodes go left vs right; recurse on the two slices.</p><pre><code>pre[0]  = root  (preorder + inorder)
post[last] = root  (postorder + inorder)
find root in inorder -> left size -> recurse both halves</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>110</td><td><a href="{{ "/p/110.html" | relative_url }}">Construct a BT from Preorder and Inorder</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">from preorder + inorder: pre[0] is the root</td></tr>
<tr class=done><td>2781</td><td><a href="{{ "/p/2781.html" | relative_url }}">Construct the Binary Tree from Postorder and Inorder Traversal</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">from postorder + inorder: post[last] is the root</td></tr>
<tr><td>2783</td><td><a href="{{ "/p/2783.html" | relative_url }}">Invert/Flip Binary Tree (Create)</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">invert / flip: swap the two children recursively</td></tr>
</tbody></table></section>
<section class="pat" id="pat-7">
<h2>7. Restructure pointers in place<span class="pat-tag">rewire L / R</span></h2>
<div class="pat-key"><p>Change the tree’s own pointers. Flatten rides a reverse-preorder with a prev pointer; tree-to-DLL rides an inorder with a prev pointer.</p><pre><code>flatten: visit right, then left, then node; node.right = prev; node.left = null; prev = node
to DLL : inorder; prev.right = cur; cur.left = prev</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>486</td><td><a href="{{ "/p/486.html" | relative_url }}">Flatten Binary Tree to Linked List</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">flatten to a linked list: reverse preorder + prev</td></tr>
<tr class=done><td>62</td><td><a href="{{ "/p/62.html" | relative_url }}">Binary Tree to Doubly Linked List</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">tree → doubly linked list: inorder + prev linking</td></tr>
<tr class=done><td>823</td><td><a href="{{ "/p/823.html" | relative_url }}">Populating Next Right Pointers in Each Node</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">connect next-right pointers: use the next links already set one level up</td></tr>
</tbody></table></section>
<section class="pat" id="pat-8">
<h2>8. Serialize / deserialize<span class="pat-tag">tree ↔ string</span></h2>
<div class="pat-key"><p>Preorder with null markers encodes any tree; rebuild by consuming the stream in the same order.</p><pre><code>serialize:   preorder, write node.val or "#" for null
deserialize: read tokens in order; "#" -> null, else make node and recurse</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>112</td><td><a href="{{ "/p/112.html" | relative_url }}">Serialize and De-serialize BT</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">serialize + deserialize with &quot;#&quot; null markers and a queue</td></tr>
</tbody></table></section>
<section class="pat" id="pat-9">
<h2>9. BST — search &amp; LCA (walk one side)<span class="pat-tag">BST superpower #1</span></h2>
<div class="pat-key"><p>In a BST, compare at the node and go <b>one</b> way, so everything here is O(height). LCA is the split node: the first place the two values stop agreeing on direction.</p><pre><code>search: while node: t==node.val? found; t&lt;node.val? go left : go right
LCA   : both &lt; node -> left; both &gt; node -> right; else node is the LCA</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2780</td><td><a href="{{ "/p/2780.html" | relative_url }}">Search in a Binary Search Tree</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">search: compare, go left or right</td></tr>
<tr><td>2398</td><td><a href="{{ "/p/2398.html" | relative_url }}">Find Min/Max in BST</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">min / max: leftmost / rightmost node</td></tr>
<tr class=done><td>107</td><td><a href="{{ "/p/107.html" | relative_url }}">Floor and Ceil in a BST</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">floor &amp; ceil: walk down, remember the best candidate</td></tr>
<tr><td>104</td><td><a href="{{ "/p/104.html" | relative_url }}">Insert a given node in BST</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">insert: walk to the empty spot and attach</td></tr>
<tr><td>102</td><td><a href="{{ "/p/102.html" | relative_url }}">Delete a node in BST</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">delete: leaf / one child / two children (swap with inorder successor)</td></tr>
<tr class=done><td>106</td><td><a href="{{ "/p/106.html" | relative_url }}">LCA in BST</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">LCA in a BST: the split node where p and q diverge</td></tr>
<tr class=done><td>101</td><td><a href="{{ "/p/101.html" | relative_url }}">Construct a BST from a preorder traversal</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">construct from preorder: recurse with an (min, max) bound</td></tr>
<tr class=done><td>2391</td><td><a href="{{ "/p/2391.html" | relative_url }}">Construct BST from given keys</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">construct from a sorted array: mid = root, recurse halves (balanced)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-10">
<h2>10. BST — kth &amp; validate (inorder is sorted)<span class="pat-tag">BST superpower #2</span></h2>
<div class="pat-key"><p>An inorder walk of a BST emits a sorted stream. Track the previous value, count to k, or run two iterators as a two-pointer.</p><pre><code>validate: inorder must be strictly increasing (keep prev)
kth     : inorder, stop at the k-th pop   (largest = reverse inorder)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>105</td><td><a href="{{ "/p/105.html" | relative_url }}">Kth Smallest and Largest element in BST</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">kth smallest / largest: inorder and count (largest = reverse inorder)</td></tr>
<tr class=done><td>100</td><td><a href="{{ "/p/100.html" | relative_url }}">Check if a tree is a BST or not</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">validate: inorder strictly increasing, or carry a (min, max) range</td></tr>
<tr><td>2775</td><td><a href="{{ "/p/2775.html" | relative_url }}">Inorder Successor/Predecessor in BST</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">successor / predecessor: walk tracking the last turn, or inorder neighbour</td></tr>
<tr class=done><td>2774</td><td><a href="{{ "/p/2774.html" | relative_url }}">Two Sum In BST | Check if there exists a pair with Sum K</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">two-sum: forward BST iterator + reverse iterator, two pointers</td></tr>
<tr><td>97</td><td><a href="{{ "/p/97.html" | relative_url }}">Correct BST with two nodes swapped</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">recover two swapped nodes: inorder finds two dips — swap them</td></tr>
<tr class=done><td>96</td><td><a href="{{ "/p/96.html" | relative_url }}">BST iterator</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">BST iterator: a controlled stack, next() = next inorder value</td></tr>
</tbody></table></section>
<section class="pat" id="pat-11">
<h2>11. BST ↔ tree bridge<span class="pat-tag">reuse the postorder template</span></h2>
<div class="pat-key"><p>These treat the BST as a plain tree: the same bottom-up postorder shape from the height family, or two inorders merged.</p><pre><code>largest BST in a tree: postorder returns {min, max, size, isBST}
merge two BSTs: inorder each -> merge two sorted lists -> build balanced</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>98</td><td><a href="{{ "/p/98.html" | relative_url }}">Largest BST in Binary Tree</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">largest BST in a tree: postorder returning {min, max, size, isBST}</td></tr>
<tr><td>2772</td><td><a href="{{ "/p/2772.html" | relative_url }}">Merge 2 BST&#x27;s</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">merge two BSTs: two inorders → merge → build balanced</td></tr>
</tbody></table></section>
