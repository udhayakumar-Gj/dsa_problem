---
title: "Revise: Recursion + Backtracking"
description: "Pattern-first revision guide for Recursion + Backtracking from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Recursion + Backtracking</span></p>
<h1>Revise — Recursion + Backtracking</h1>
<p class="revise-blurb">Grouped by the technique you reach for, straight from your revise notes. One idea runs through almost all of it: <b>find the base case, at each step try every choice, recurse, then undo the choice</b> — that undo is the “backtrack”. Two shapes do the heavy lifting: <b>pick / not-pick</b> on an index for subsequences, and a <b>for-loop from a start index</b> for combinations and permutations. Everything else is a <b>rule</b> or a <b>grid</b> layered on top. Each card has the template and a one-line trigger; click a problem for the full walkthrough.</p>
<p class="revise-stat">28 problems across 6 patterns · 20 solved.</p>
<p class="revise-fund"><b>Fundamentals first:</b> <a href="{{ "/p/2400.html" | relative_url }}">Learn All Patterns of Subsequences (Theory)</a>.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">Pure recursion — one call on a smaller input</a> <span class="glance-tag">no choice tree</span> <span class="glance-n">5</span></li>
<li><a href="#pat-2">Subsequences — pick / not-pick</a> <span class="glance-tag">the workhorse</span> <span class="glance-n">6</span></li>
<li><a href="#pat-3">Combinations — loop from a start index</a> <span class="glance-tag">for-loop recursion</span> <span class="glance-n">4</span></li>
<li><a href="#pat-4">Permutations — every ordering</a> <span class="glance-tag">fix a position</span> <span class="glance-n">2</span></li>
<li><a href="#pat-5">Partition &amp; build a string under a rule</a> <span class="glance-tag">cut / grow with a check</span> <span class="glance-n">6</span></li>
<li><a href="#pat-6">Grid &amp; constraint — place → recurse → undo</a> <span class="glance-tag">classic backtracking</span> <span class="glance-n">5</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>Before writing a line, name three things: the <b>base case</b> (when do I record or stop?), the <b>choices</b> at this step, and what to <b>undo</b> after each choice. The body then writes itself.</li>
<li>Two shapes cover most of it: <b>pick / not-pick</b> (recurse index+1 on both branches) for subsequences; a <b>for-loop from a start index</b> for combinations and permutations. Choose by “does order matter, and can I reuse an element?”</li>
<li>Mutate one shared path in place, but <b>undo every change on the way back</b> — remove the last element, unmark the visited cell. A missing undo is the single most common bug.</li>
<li>Duplicates in the input → <b>sort first</b>, then skip equal siblings (<code>arr[i]==arr[i-1]</code>). Sorting also lets you <b>prune</b>: once <code>arr[i] &gt; remaining</code> you can break.</li>
<li>“Count” or “does one exist” need no stored paths — return an <b>int</b> (pick + not-pick) or a <b>boolean</b> (short-circuit the instant you succeed).</li>
<li>Know the cost out loud: ~<b>2^n</b> subsequences, <b>n!</b> permutations, <b>k^n</b> for k choices over n slots — it is (number of leaves) × (work per leaf).</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>Forgetting the <b>undo</b>: you add to the path or mark a cell but never remove / unmark after the recursive call, so sibling branches run on stale state.</li>
<li>Storing the mutable path directly — every stored result then points at the <b>same list</b>, which ends up empty. Store a <b>copy</b> (<code>new ArrayList&lt;&gt;(cur)</code>).</li>
<li>Duplicate results: you didn’t <b>sort + skip</b> equal values, or you skipped with <code>arr[i]==arr[i-1]</code> but dropped the <code>i&gt;start</code> guard and killed the first legitimate use too.</li>
<li>Combination Sum I vs II: reuse allowed → recurse the <b>same index</b>; each element once → recurse <b>i+1</b>. Swapping these either misses repeats or loops forever.</li>
<li>No pruning: without sorting and an <code>arr[i] &gt; target</code> break, combination searches walk dead branches and TLE.</li>
<li>Grid backtracking without a <b>bounds + visited</b> check <i>before</i> recursing → out-of-range or revisiting the same cell forever.</li>
<li>One-solution solvers (Sudoku, maze-exists, the first N-Queens board) must <b>return a boolean up the stack and stop at the first success</b>; ignoring that return keeps searching or loses the solved grid.</li>
<li>Indexing <code>arr[i]</code> before the <code>i==n</code> base case → index out of bounds. Check the base case first.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. Pure recursion — one call on a smaller input<span class="pat-tag">no choice tree</span></h2>
<div class="pat-key"><p>Recursion before backtracking: trust the call on the smaller input, define the base case, combine. Fast power halves the exponent; stack problems use the call stack itself as storage — pop, recurse on the rest, then place the value on the way back up.</p><pre><code>f(n):  if base(n): return base_value;  return combine(n, f(smaller(n)))
pow(x,n): h = pow(x, n/2); return n%2==0 ? h*h : h*h*x        // n&lt;0 -&gt; 1/pow(x,-n)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th class="plink">Problem link</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2855</td><td><a href="{{ "/p/2855.html" | relative_url }}">Pow(x, n)</a></td><td><span class="badge badge-easy">Easy</span></td><td class="plink"><a href="https://leetcode.com/problems/powx-n/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">fast power: h = pow(x, n/2); square it, ×x when n is odd; n&lt;0 -&gt; 1/result</td></tr>
<tr><td>222</td><td><a href="{{ "/p/222.html" | relative_url }}">Count Good Numbers</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/count-good-numbers/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell"></td><td class="cue">count good numbers: even spots = 5 even-digit choices, odd spots = 4 primes -&gt; fast modular power</td></tr>
<tr><td>2862</td><td><a href="{{ "/p/2862.html" | relative_url }}">Recursive Implementation of atoi()</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/string-to-integer-atoi/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell"></td><td class="cue">atoi: consume one char per call — handle sign, then value = value*10 + digit</td></tr>
<tr><td>2858</td><td><a href="{{ "/p/2858.html" | relative_url }}">Sort a stack using recursion</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/sort-a-stack/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell"></td><td class="cue">sort a stack: pop the top, sort the rest, insert the popped value back in order</td></tr>
<tr><td>901</td><td><a href="{{ "/p/901.html" | relative_url }}">Reverse a Stack</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/reverse-a-stack/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell"></td><td class="cue">reverse a stack: pop all via recursion, insert each at the bottom on the way back</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. Subsequences — pick / not-pick<span class="pat-tag">the workhorse</span></h2>
<div class="pat-key"><p>The core shape. At index <code>i</code> you branch twice: take <code>arr[i]</code> and recurse <code>i+1</code>, or skip it and recurse <code>i+1</code>. The base case is the end of the array — that leaf is one subsequence. Count by returning pick+not-pick; check-exists by short-circuiting on success; kill duplicates (Subsets II) by sorting and skipping a run of equal values.</p><pre><code>f(i, cur):
  if i == n: record(cur); return             // leaf = one subsequence
  cur.add(arr[i]); f(i+1, cur)                // pick
  cur.removeLast(); f(i+1, cur)               // not-pick  (undo the add!)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th class="plink">Problem link</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>867</td><td><a href="{{ "/p/867.html" | relative_url }}">Subsets I</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/subset-sums2234/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">subsets I: pick / not-pick at each index; every leaf is one subset</td></tr>
<tr class=done><td>878</td><td><a href="{{ "/p/878.html" | relative_url }}">Power Set</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/subsets/" target="_blank" rel="noopener">LeetCode ↗</a> · <a href="https://www.geeksforgeeks.org/problems/power-set4302/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode, GeeksforGeeks">✓</td><td class="cue">power set: same pick / not-pick, or map bits 0..2^n−1 to elements</td></tr>
<tr><td>2805</td><td><a href="{{ "/p/2805.html" | relative_url }}">Subset Sums</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/subset-sums2234/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell"></td><td class="cue">subset sums: carry the running sum, record it at the leaf</td></tr>
<tr class=done><td>879</td><td><a href="{{ "/p/879.html" | relative_url }}">Check if there exists a subsequence with sum K</a></td><td><span class="badge badge-easy">Easy</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/check-if-there-exists-a-subsequence-with-sum-k/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">subsequence with sum K exists: pick / not-pick, return true the moment the sum hits K</td></tr>
<tr class=done><td>880</td><td><a href="{{ "/p/880.html" | relative_url }}">Count all subsequences with sum K</a></td><td><span class="badge badge-easy">Easy</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/perfect-sum-problem5633/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">count subsequences with sum K: return pick + not-pick; at i==n add 1 if sum==K</td></tr>
<tr class=done><td>868</td><td><a href="{{ "/p/868.html" | relative_url }}">Subsets II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/subsets-ii/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">subsets II: sort, then in the not-pick / loop branch skip arr[i]==arr[i-1] to drop duplicates</td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. Combinations — loop from a start index<span class="pat-tag">for-loop recursion</span></h2>
<div class="pat-key"><p>The other shape: loop over candidates from a <code>start</code> index, pick one, recurse, undo. Recurse the <b>same</b> index to allow reuse; recurse <b>i+1</b> to use each once; skip <code>arr[i]==arr[i-1]</code> inside the loop to avoid duplicate combos. Sort so you can prune once a candidate exceeds the remaining target.</p><pre><code>f(start, target, cur):
  if target == 0: record(cur); return
  for i = start..n-1:
    if arr[i] &gt; target: break                  // sorted -> prune
    if i&gt;start &amp;&amp; arr[i]==arr[i-1]: continue    // skip duplicate (II)
    cur.add(arr[i]); f(i or i+1, target-arr[i], cur); cur.removeLast()   // undo</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th class="plink">Problem link</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>864</td><td><a href="{{ "/p/864.html" | relative_url }}">Combination Sum</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/combination-sum/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">combination sum I: unlimited reuse -&gt; recurse the SAME index i</td></tr>
<tr class=done><td>865</td><td><a href="{{ "/p/865.html" | relative_url }}">Combination Sum II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/combination-sum-ii/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">combination sum II: sorted, each once; skip arr[i]==arr[i-1] in the loop, recurse i+1</td></tr>
<tr class=done><td>866</td><td><a href="{{ "/p/866.html" | relative_url }}">Combination Sum III</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/combination-sum-iii/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">combination sum III: fixed count k drawn from 1..9; stop when size==k and target==0</td></tr>
<tr class=done><td>875</td><td><a href="{{ "/p/875.html" | relative_url }}">Letter Combinations of a Phone Number</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://leetcode.com/problems/letter-combinations-of-a-phone-number/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">letter combinations: map each digit -&gt; its letters, loop them, recurse the next digit</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. Permutations — every ordering<span class="pat-tag">fix a position</span></h2>
<div class="pat-key"><p>Order matters, so each position may use any <b>unused</b> element. Keep a <code>used[]</code> flag (or swap the element into place), recurse the next position, then undo both. The base case is all positions filled. K-th permutation is the exception — don’t enumerate, pick each digit directly with factorials.</p><pre><code>perm(cur, used):
  if cur.size == n: record(cur); return
  for i = 0..n-1:
    if used[i]: continue
    used[i]=true; cur.add(arr[i])
    perm(cur, used)
    cur.removeLast(); used[i]=false             // undo both</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th class="plink">Problem link</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>821</td><td><a href="{{ "/p/821.html" | relative_url }}">Permutations of a String</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/permutations/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">permutations of a string: used[] flag (or swap) to fix each slot; undo on return</td></tr>
<tr><td>818</td><td><a href="{{ "/p/818.html" | relative_url }}">Permutation Sequence</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/permutation-sequence/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell"></td><td class="cue">k-th permutation sequence: don’t list all — fix each digit via (k-1)/(n-1)!, then shrink k and n</td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. Partition &amp; build a string under a rule<span class="pat-tag">cut / grow with a check</span></h2>
<div class="pat-key"><p>Walk a cut point or a build position; make a move only when a rule holds, recurse, then undo. Palindrome partitioning cuts where the prefix is a palindrome; parentheses add “(” while open&lt;n and “)” while close&lt;open; the binary-string rule forbids two 1s in a row. Word-break tries every dictionary prefix (memoise the index); expression-add-operators carries the running value and last operand so it can handle ×.</p><pre><code>solve(index, path):
  if index == n: record(path); return
  for each choice c legal at index:          // palindrome? bracket ok? digit rule?
    apply c; solve(next(index), path); undo c</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th class="plink">Problem link</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>871</td><td><a href="{{ "/p/871.html" | relative_url }}">Palindrome partitioning</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://leetcode.com/problems/palindrome-partitioning/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">palindrome partitioning: cut at every i where s[start..i] is a palindrome, recurse the rest</td></tr>
<tr class=done><td>876</td><td><a href="{{ "/p/876.html" | relative_url }}">Generate Parentheses</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/generate-parentheses/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">generate parentheses: add &quot;(&quot; while open&lt;n, &quot;)&quot; while close&lt;open; leaf when both ==n</td></tr>
<tr class=done><td>493</td><td><a href="{{ "/p/493.html" | relative_url }}">Generate Binary Strings Without Consecutive 1s</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/generate-binary-strings-without-adjacent-zeros/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">binary strings w/o consecutive 1s: may always add 0; add 1 only if the previous char is not 1</td></tr>
<tr class=done><td>4</td><td><a href="{{ "/p/4.html" | relative_url }}">Word Break</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/word-break/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">word break (can split?): try every dictionary prefix, recurse the suffix; memoise the index</td></tr>
<tr><td>2757</td><td><a href="{{ "/p/2757.html" | relative_url }}">Word Break (print all ways)</a></td><td><span class="badge badge-medium">Medium</span></td><td class="plink"><a href="https://leetcode.com/problems/word-break-ii/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell"></td><td class="cue">word break, print all ways: same prefix split, collect the full sentence at each complete cut</td></tr>
<tr><td>3</td><td><a href="{{ "/p/3.html" | relative_url }}">Expression Add Operators</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://leetcode.com/problems/expression-add-operators/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell"></td><td class="cue">expression add operators: between digits try +, −, × or glue; track value &amp; last operand for ×</td></tr>
</tbody></table></section>
<section class="pat" id="pat-6">
<h2>6. Grid &amp; constraint — place → recurse → undo<span class="pat-tag">classic backtracking</span></h2>
<div class="pat-key"><p>The textbook loop: try a placement, check it is safe/legal, recurse; if the branch fails, undo it and try the next. Mark visited and unmark on return. One-solution solvers return a boolean up the stack and stop at the first success. Sudoku box of cell (r,c) is index <code>3*(r/3)+c/3</code>; cell j inside a box sits at row <code>3*(r/3)+j/3</code>, col <code>3*(c/3)+j%3</code>.</p><pre><code>solve(pos):
  if pos past end: return true                  // or record a full solution
  for each choice at pos:
    if !safe(choice): continue
    place(choice)
    if solve(next(pos)): return true            // stop at first solution
    unplace(choice)                             // backtrack
  return false</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th class="plink">Problem link</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>872</td><td><a href="{{ "/p/872.html" | relative_url }}">Rat in a Maze</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/rat-in-a-maze-problem/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">rat in a maze: move D/L/R/U if in-bounds, open and unvisited; mark, recurse, unmark</td></tr>
<tr class=done><td>874</td><td><a href="{{ "/p/874.html" | relative_url }}">Word Search</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://leetcode.com/problems/word-search/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">word search: from each cell match letters in 4 directions, mark visited, backtrack on mismatch</td></tr>
<tr class=done><td>870</td><td><a href="{{ "/p/870.html" | relative_url }}">N Queen</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://leetcode.com/problems/n-queens/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">N-Queens: one queen per column; safe() checks the row and both diagonals; backtrack</td></tr>
<tr class=done><td>869</td><td><a href="{{ "/p/869.html" | relative_url }}">M Coloring Problem</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://www.geeksforgeeks.org/problems/m-coloring-problem-1587115620/1" target="_blank" rel="noopener">GFG ↗</a></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">M-colouring: colour node by node; a colour is safe if no neighbour already has it; backtrack</td></tr>
<tr class=done><td>873</td><td><a href="{{ "/p/873.html" | relative_url }}">Sudoku Solver</a></td><td><span class="badge badge-hard">Hard</span></td><td class="plink"><a href="https://leetcode.com/problems/sudoku-solver/" target="_blank" rel="noopener">LeetCode ↗</a></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">sudoku solver: try 1–9 in each empty cell, keep it if valid in row/col/box, else reset and backtrack</td></tr>
</tbody></table></section>
