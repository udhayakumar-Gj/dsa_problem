---
title: "Revise: Stacks and Queues"
description: "Pattern-first revision guide for Stacks and Queues from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Stacks and Queues</span></p>
<h1>Revise — Stacks and Queues</h1>
<p class="revise-blurb">Grouped by the technique you reach for, not by difficulty, following the stacks-and-queues section of your revise doc. Two structures, a handful of moves. (1) A stack’s superpower is to <b>remember the last unresolved thing until its match arrives</b> — that is brackets, expression evaluation, and every <b>monotonic stack</b>, where you pop while the incoming element beats the top. (2) A queue or <b>deque</b> carries order-preserving and <b>windowed</b> work. Each card has the template and a one-line trigger; click a problem for the full walkthrough.</p>
<p class="revise-stat">36 problems across 8 patterns · 22 solved.</p>
<p class="revise-fund"><b>Fundamentals first:</b> <a href="{{ "/p/390.html" | relative_url }}">Implement Stack using Arrays</a> · <a href="{{ "/p/387.html" | relative_url }}">Implement Queue using Arrays</a> · <a href="{{ "/p/392.html" | relative_url }}">Implement Stack using Queue</a> · <a href="{{ "/p/389.html" | relative_url }}">Implement Queue using Stack</a>.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">Implement the core structures</a> <span class="glance-tag">the alphabet</span> <span class="glance-n">8</span></li>
<li><a href="#pat-2">Valid parentheses &amp; min-stack</a> <span class="glance-tag">match &amp; track</span> <span class="glance-n">3</span></li>
<li><a href="#pat-3">Expression conversion (infix ↔ prefix ↔ postfix)</a> <span class="glance-tag">operator stack</span> <span class="glance-n">6</span></li>
<li><a href="#pat-4">Monotonic stack — next / previous greater or smaller</a> <span class="glance-tag">the #1 pattern</span> <span class="glance-n">8</span></li>
<li><a href="#pat-5">Stack simulation — collide &amp; cancel</a> <span class="glance-tag">pop on a rule</span> <span class="glance-n">2</span></li>
<li><a href="#pat-6">Monotonic stack — histogram, area &amp; contribution</a> <span class="glance-tag">sum over spans</span> <span class="glance-n">6</span></li>
<li><a href="#pat-7">Monotonic deque — sliding window</a> <span class="glance-tag">window extreme</span> <span class="glance-n">1</span></li>
<li><a href="#pat-8">Design a data structure (map + linked list)</a> <span class="glance-tag">O(1) get / put</span> <span class="glance-n">2</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>Reach for a <b>stack</b> the moment you read <i>previous / next greater or smaller</i>, <i>nearest</i>, <i>balanced</i>, <i>undo / redo</i>, <i>evaluate an expression</i>, or <i>remove to keep a monotonic order</i> — those keywords almost always mean push / pop.</li>
<li><b>Monotonic-stack recipe:</b> decide (a) increasing or decreasing, (b) store <b>indices</b>, not values (you usually need the distance), (c) pop while the top <b>loses</b> to the current element — the thing you pop has just found its answer.</li>
<li>Next vs previous, greater vs smaller is two knobs: scan <b>left→right</b> for <i>previous</i>, <b>right→left</b> for <i>next</i>; keep a <b>decreasing</b> stack for <i>greater</i>, an <b>increasing</b> one for <i>smaller</i>.</li>
<li><b>Circular array</b> (next greater II): loop <code>2n</code> times using <code>i % n</code>, or imagine the array appended to itself.</li>
<li>A <b>monotonic deque</b> is the sliding-window form of a monotonic stack: drop stale indices off the <b>front</b> (out of window) and smaller tails off the <b>back</b>; the front is the window extreme.</li>
<li>Every index is pushed and popped <b>once</b>, so these run in O(n) even with a nested <code>while</code> — don’t let the inner loop fool you into reading it as O(n²).</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>Array stack / queue: guard underflow and overflow, and a <b>circular</b> queue needs <code>(tail+1)%cap</code> plus a <b>count</b> to tell full from empty.</li>
<li>Storing <b>values</b> in a monotonic stack when you needed <b>indices</b> (span, area, distance). Store the index and read the value via <code>arr[stack.top()]</code>.</li>
<li>Strict vs non-strict comparison (<code>&gt;</code> vs <code>&gt;=</code>) double-counts or skips equal elements — <i>sum of subarray minimums</i> must break ties on exactly one side.</li>
<li><b>Largest rectangle:</b> no sentinel. Append a 0-height bar and treat the empty stack as index −1 so every bar is popped and measured.</li>
<li><b>Trapping rain water:</b> water over a bar is <code>min(maxLeft, maxRight) − height</code>, never one side alone; clamp negatives to 0.</li>
<li><b>Expression conversion:</b> mishandling operator <b>precedence</b> and the right-associative <code>^</code>; and for <i>prefix</i> you reverse the string, swap brackets, convert, then reverse the result.</li>
<li><b>Min stack:</b> push the min <b>alongside</b> each value (a pair) or use the encoded-value trick — a single shared min variable breaks after a pop.</li>
<li><b>LRU / LFU:</b> updating the hashmap but forgetting to <b>relink the node</b> (or vice-versa). Every <code>get</code> / <code>put</code> keeps both in sync, and <code>put</code> on an existing key updates, it does not add a duplicate.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. Implement the core structures<span class="pat-tag">the alphabet</span></h2>
<div class="pat-key"><p>Know the four structures cold before the patterns: array (fixed, index + size), linked list (grows freely), and the two cross-implementations. This is the warm-up most interviews open with.</p><pre><code>stack(array): push a[++top]=x; pop returns a[top--]
queue(array): enqueue a[rear++]; dequeue a[front++]   // circular: %cap + count
stack↔queue: make one op O(n) (push- or pop-costly), the other O(1)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>390</td><td><a href="{{ "/p/390.html" | relative_url }}">Implement Stack using Arrays</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">array + top index: push / pop / peek in O(1)</td></tr>
<tr class=done><td>387</td><td><a href="{{ "/p/387.html" | relative_url }}">Implement Queue using Arrays</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">array as a circular queue: front, rear, size, wrap with %cap</td></tr>
<tr><td>391</td><td><a href="{{ "/p/391.html" | relative_url }}">Implement stack using Linkedlist</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">linked list: push / pop at the head</td></tr>
<tr><td>388</td><td><a href="{{ "/p/388.html" | relative_url }}">Implement queue using Linkedlist</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">linked list: enqueue at tail, dequeue at head (keep both pointers)</td></tr>
<tr class=done><td>392</td><td><a href="{{ "/p/392.html" | relative_url }}">Implement Stack using Queue</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">stack using 2 queues: make push O(n) by rotating, pop O(1)</td></tr>
<tr class=done><td>2808</td><td><a href="{{ "/p/2808.html" | relative_url }}">Implement Stack using Queue (using single queue)</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">stack using 1 queue: after each enqueue, rotate it size−1 times</td></tr>
<tr class=done><td>389</td><td><a href="{{ "/p/389.html" | relative_url }}">Implement Queue using Stack</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">queue using 2 stacks: amortised O(1), move between in / out stacks</td></tr>
<tr><td>936</td><td><a href="{{ "/p/936.html" | relative_url }}">Sort a Stack</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">sort a stack with recursion: pop all, insert each into its sorted place</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. Valid parentheses &amp; min-stack<span class="pat-tag">match &amp; track</span></h2>
<div class="pat-key"><p>The two simplest one-pass stack uses. Brackets: push openers, every closer must match the current top. Min stack: carry the running minimum next to each value so <code>getMin</code> stays O(1).</p><pre><code>balanced: open? push; close? empty or top≠match → false; end: stack must be empty
minStack: push (x, min(x, curMin)); getMin = top.min</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>966</td><td><a href="{{ "/p/966.html" | relative_url }}">Balanced Paranthesis</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">push openers, each closer matches the top; empty at the end = valid</td></tr>
<tr class=done><td>958</td><td><a href="{{ "/p/958.html" | relative_url }}">Implement Min Stack</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">store (value, min-so-far) per entry; push / pop / top / getMin all O(1)</td></tr>
<tr class="ext"><td>—</td><td><a href="https://leetcode.com/problems/longest-valid-parentheses/" target="_blank" rel="noopener">Longest Valid Parentheses ↗</a></td><td></td><td class="done-cell"></td><td class="cue">stack of indices; keep a base index of the last unmatched &quot;)&quot; <span class="ext-tag">(LeetCode, not in the sheet)</span></td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. Expression conversion (infix ↔ prefix ↔ postfix)<span class="pat-tag">operator stack</span></h2>
<div class="pat-key"><p>One shunting-yard engine covers all six. Operands go straight to output; operators wait on a stack by <b>precedence</b> (right-associative <code>^</code>); brackets gate the flush. Prefix work = reverse, swap brackets, run the postfix logic, reverse back.</p><pre><code>infix→postfix: operand→out; '(' push; ')' pop to '('; op: pop while prec(top)≥prec(op), then push
from postfix: scan L→R, on an operator pop two operands, push the combined string
from prefix : scan R→L, same idea</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>586</td><td><a href="{{ "/p/586.html" | relative_url }}">Infix to Postfix Conversion</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">infix→postfix: operator stack by precedence, flush on ) and at the end</td></tr>
<tr><td>587</td><td><a href="{{ "/p/587.html" | relative_url }}">Infix to Prefix Conversion</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">infix→prefix: reverse + swap brackets → infix→postfix → reverse the result</td></tr>
<tr><td>824</td><td><a href="{{ "/p/824.html" | relative_url }}">Postfix to Infix Conversion</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">postfix→infix: pop two operands, wrap (a op b), push back</td></tr>
<tr><td>848</td><td><a href="{{ "/p/848.html" | relative_url }}">Prefix to Infix Conversion</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">prefix→infix: scan right→left, pop two, wrap (a op b)</td></tr>
<tr><td>849</td><td><a href="{{ "/p/849.html" | relative_url }}">Prefix to Postfix Conversion</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">prefix→postfix: scan right→left, pop two, emit a b op</td></tr>
<tr><td>825</td><td><a href="{{ "/p/825.html" | relative_url }}">Postfix to Prefix Conversion</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">postfix→prefix: scan left→right, pop two, emit op a b</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. Monotonic stack — next / previous greater or smaller<span class="pat-tag">the #1 pattern</span></h2>
<div class="pat-key"><p>The highest-value stack pattern. Keep a monotonic stack of <b>indices</b>; when the incoming element breaks the order, each index you pop has just found its nearest greater / smaller neighbour. Scan direction picks previous vs next; stack order picks greater vs smaller.</p><pre><code>next greater: scan R→L; while stack and a[top]≤a[i]: pop; ans[i]=top or -1; push i
circular (NGE II): run i from 2n−1 down to 0, index with i%n
stock span: previous-greater index; span = i − prevGreaterIndex</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>968</td><td><a href="{{ "/p/968.html" | relative_url }}">Next Greater Element</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">next greater I: monotonic stack, map each value → its NGE</td></tr>
<tr class=done><td>969</td><td><a href="{{ "/p/969.html" | relative_url }}">Next Greater Element - 2</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">next greater II (circular): iterate 2n with i%n over a decreasing stack</td></tr>
<tr class=done><td>768</td><td><a href="{{ "/p/768.html" | relative_url }}">Next Smaller Element</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">next smaller: same loop, pop while top ≥ current</td></tr>
<tr class="ext"><td>—</td><td><a href="https://www.geeksforgeeks.org/problems/previous-greater-element/1" target="_blank" rel="noopener">Previous Greater Element ↗</a></td><td></td><td class="done-cell"></td><td class="cue">scan left→right; nearest greater to the left <span class="ext-tag">(GFG, not in the sheet)</span></td></tr>
<tr class="ext"><td>—</td><td><a href="https://www.geeksforgeeks.org/problems/previous-smaller-element/1" target="_blank" rel="noopener">Previous Smaller Element ↗</a></td><td></td><td class="done-cell"></td><td class="cue">scan left→right; nearest smaller to the left <span class="ext-tag">(GFG, not in the sheet)</span></td></tr>
<tr><td>285</td><td><a href="{{ "/p/285.html" | relative_url }}">Number of Greater Elements to the Right</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">count of greater elements to the right: monotonic stack / BIT</td></tr>
<tr class=done><td>964</td><td><a href="{{ "/p/964.html" | relative_url }}">Stock span problem</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">stock span: previous-greater index, span = i − that index</td></tr>
<tr class=done><td>970</td><td><a href="{{ "/p/970.html" | relative_url }}">Remove K Digits</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">remove K digits: monotonic-increasing greedy, pop while top &gt; digit and k &gt; 0</td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. Stack simulation — collide &amp; cancel<span class="pat-tag">pop on a rule</span></h2>
<div class="pat-key"><p>Push elements, but on arrival pop the top while a <b>collision rule</b> holds. The stack keeps the survivors.</p><pre><code>asteroid: a left-mover meets a right-mover on top → compare sizes, pop the loser (or both)
celebrity: eliminate pairwise — the one who knows the other is out — then verify the survivor</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>967</td><td><a href="{{ "/p/967.html" | relative_url }}">Asteroid Collision</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">asteroid collision: pop while a surviving right-mover meets a smaller left-mover</td></tr>
<tr class=done><td>957</td><td><a href="{{ "/p/957.html" | relative_url }}">Celebrity Problem</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">celebrity: eliminate candidates (stack / two pointers), then verify the row and column</td></tr>
</tbody></table></section>
<section class="pat" id="pat-6">
<h2>6. Monotonic stack — histogram, area &amp; contribution<span class="pat-tag">sum over spans</span></h2>
<div class="pat-key"><p>For each element find the <b>span</b> where it is the extreme, using previous / next smaller (or greater); then turn that span into an area, a count, or trapped water. One monotonic pass finds the boundaries.</p><pre><code>largest rect: increasing stack; on a smaller bar pop, area = h × (i − prevSmaller − 1)
subarray min: contribution = a[i] × (i − PSE) × (NSE − i), summed
trap water  : water[i] = min(prefMax, sufMax) − h[i]</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>959</td><td><a href="{{ "/p/959.html" | relative_url }}">Largest rectangle in a histogram</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">largest rectangle in histogram: increasing stack, pop on a smaller bar, measure area</td></tr>
<tr class=done><td>962</td><td><a href="{{ "/p/962.html" | relative_url }}">Maximum Rectangles</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">maximal rectangle: build a histogram per row, run largest-rectangle on each row</td></tr>
<tr><td>687</td><td><a href="{{ "/p/687.html" | relative_url }}">Maximum of Minimums for Every Window Size</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">max of minimums for every window size: NSE + PSE give each element’s window, fill by span length</td></tr>
<tr class=done><td>971</td><td><a href="{{ "/p/971.html" | relative_url }}">Sum of Subarray Minimums</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">sum of subarray minimums: each a[i] contributes a[i] × (i − PSE) × (NSE − i)</td></tr>
<tr class=done><td>972</td><td><a href="{{ "/p/972.html" | relative_url }}">Sum of Subarray Ranges</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">sum of subarray ranges: (sum of maxes − sum of mins), each by contribution</td></tr>
<tr class=done><td>965</td><td><a href="{{ "/p/965.html" | relative_url }}">Trapping Rainwater</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">trapping rainwater: prefix / suffix max (or two pointers); water = min(L, R) − h</td></tr>
</tbody></table></section>
<section class="pat" id="pat-7">
<h2>7. Monotonic deque — sliding window<span class="pat-tag">window extreme</span></h2>
<div class="pat-key"><p>A deque of <b>indices</b> held in decreasing value order. Drop indices that fell out of the window off the front, drop smaller tails off the back; the front is the window maximum.</p><pre><code>for i: if front ≤ i−k: popFront; while a[back] ≤ a[i]: popBack; push i; if i≥k−1: out += a[front]</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>963</td><td><a href="{{ "/p/963.html" | relative_url }}">Sliding Window Maximum</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">sliding window maximum: decreasing deque of indices, the front is the max</td></tr>
</tbody></table></section>
<section class="pat" id="pat-8">
<h2>8. Design a data structure (map + linked list)<span class="pat-tag">O(1) get / put</span></h2>
<div class="pat-key"><p>Combine a <b>hashmap</b> (key → node) with a <b>linked structure</b> ordered by recency or frequency, so both lookup and reorder are O(1). Draw the pointer moves before you code.</p><pre><code>LRU: map + doubly linked list; get → move node to front; put → insert / update, evict the tail
LFU: map + (freq → ordered set) + minFreq; bump freq on access, evict least-freq then least-recent</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>961</td><td><a href="{{ "/p/961.html" | relative_url }}">LRU Cache</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">LRU cache: hashmap + doubly linked list; move-to-front on use, evict the LRU tail</td></tr>
<tr class=done><td>960</td><td><a href="{{ "/p/960.html" | relative_url }}">LFU Cache</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">LFU cache: key→node and freq→LinkedHashSet, updateFreq; evict least-frequent then oldest</td></tr>
</tbody></table></section>
