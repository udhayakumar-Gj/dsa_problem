---
title: "Revise: Dynamic Programming"
description: "Pattern-first revision guide for Dynamic Programming from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Dynamic Programming</span></p>
<h1>Revise — Dynamic Programming</h1>
<p class="revise-blurb">Grouped by the technique you reach for, following the DP track of your revise doc — not by difficulty. One method covers almost everything: (1) define the <b>state</b> (the few indices that pin down a subproblem), (2) write the <b>recurrence</b> as <b>pick / not-pick</b> (or the natural transition for grids and intervals), (3) <b>memoize</b> top-down on that state, then (4) optionally <b>tabulate</b> bottom-up and <b>space-optimise</b> to a row or two. Every card gives the state, the recurrence template and a one-line trigger; click a problem for the full walkthrough.</p>
<p class="revise-stat">59 problems across 8 patterns · 37 solved.</p>
<p class="revise-fund"><b>Fundamentals first:</b> <a href="{{ "/p/1195.html" | relative_url }}">Introduction to DP</a>.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">1D linear — the one-index line</a> <span class="glance-tag">the #1 starter</span> <span class="glance-n">7</span></li>
<li><a href="#pat-2">2D / grids — move through a matrix</a> <span class="glance-tag">state = (row, col)</span> <span class="glance-n">7</span></li>
<li><a href="#pat-3">Subsequences / knapsack — pick or not-pick</a> <span class="glance-tag">the master pattern</span> <span class="glance-n">11</span></li>
<li><a href="#pat-4">DP on strings — two indices (i, j)</a> <span class="glance-tag">match → diagonal</span> <span class="glance-n">10</span></li>
<li><a href="#pat-5">DP on stocks — a small state machine</a> <span class="glance-tag">state = holding?</span> <span class="glance-n">6</span></li>
<li><a href="#pat-6">DP on LIS — longest increasing subsequence</a> <span class="glance-tag">carry the prev index</span> <span class="glance-n">7</span></li>
<li><a href="#pat-7">Partition / MCM — try every split</a> <span class="glance-tag">loop k in (i, j)</span> <span class="glance-n">9</span></li>
<li><a href="#pat-8">DP on squares &amp; rectangles</a> <span class="glance-tag">best shape ending here</span> <span class="glance-n">2</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>Write the <b>state</b> first: the smallest set of indices that fully describes a subproblem. “What do I still need to decide, and what have I used up?” — those become your parameters.</li>
<li>Default to <b>pick / not-pick</b>. Most 1D, subsequence and knapsack problems are exactly: skip this item, or take it and move the index / shrink the target.</li>
<li>Start <b>top-down</b> (recursion + memo): write the brute-force recursion, then cache on the state. Convert to <b>tabulation</b> only if you need it, and <b>space-optimise</b> last — correctness before cleverness.</li>
<li>0/1 vs <b>unbounded</b>: if an item can be reused, the “pick” branch <b>stays at the same index</b> (<code>f(i, t−a[i])</code>); 0/1 moves to <code>i−1</code>.</li>
<li>Can’t fix one split? It’s a <b>partition DP</b>: loop every <code>k</code> in the interval and recurse on both sides. Burst balloons / MCM / stick cutting all share this shape.</li>
<li>For counting problems <b>sum</b> the branches; for optimisation take <b>max / min</b>; for feasibility <b>OR</b> them — same recurrence, different combine.</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>Memo array not initialised to a clear “unfilled” sentinel (e.g. <code>-1</code>) — then a real answer of 0 looks uncomputed and you recompute (or loop) forever.</li>
<li>Base cases wrong or missing: handle <code>t==0</code> (often success) <b>separately</b> from <code>i&lt;0</code> (often failure). Draw the smallest input and check it by hand.</li>
<li>0/1 knapsack family: the “pick” branch must go to <code>i−1</code>. Writing <code>f(i, t−a[i])</code> silently turns it into the <b>unbounded</b> version.</li>
<li>String DP index offset: with a 1-based table, index 0 is the <b>empty prefix</b>, so compare <code>s1[i−1]</code> vs <code>s2[j−1]</code>, not <code>s1[i]</code>. Off-by-one here is the classic bug.</li>
<li>Space-optimising a 0/1 knapsack in a 1D array: iterate the capacity <b>high → low</b>, or you reuse an item within the same row and get the unbounded answer.</li>
<li>Circular problems (House Robber II and friends): don’t DP the ring directly — run the linear DP twice (drop the first element, then drop the last) and take the max.</li>
<li>Burst balloons / MCM: fix the right thing. For balloons <code>k</code> is the <b>last</b> balloon burst in the range, so its multiplied neighbours are the two range ends — not the first burst.</li>
<li>No overlapping subproblems means DP buys nothing — it is greedy or plain recursion. Confirm the state actually recurs before you reach for a table.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. 1D linear — the one-index line<span class="pat-tag">the #1 starter</span></h2>
<div class="pat-key"><p>State is a single index <code>i</code>; the answer at <code>i</code> is built from a constant number of earlier answers. Write it as pick / not-pick (or “this step / that step”), memoize on <code>i</code>, then roll the array down to two variables.</p><pre><code>f(i): i==0 -&gt; base; i&lt;0 -&gt; 0
      f(i) = combine(f(i-1), f(i-2), ...)   // e.g. f(i-1)+f(i-2), or max(f(i-1), a[i]+f(i-2))
tabulate: dp[0]=base; for i: dp[i]=combine(dp[i-1], dp[i-2])
space:    keep only prev, prev2</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>287</td><td><a href="{{ "/p/287.html" | relative_url }}">Climbing stairs</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">ways(i) = ways(i-1) + ways(i-2) — Fibonacci shape</td></tr>
<tr class=done><td>288</td><td><a href="{{ "/p/288.html" | relative_url }}">Frog Jump</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">frog: f(i) = min(f(i-1)+|h[i]-h[i-1]|, f(i-2)+|h[i]-h[i-2]|)</td></tr>
<tr class=done><td>289</td><td><a href="{{ "/p/289.html" | relative_url }}">Frog jump with K distances</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">same, but loop the last K jumps and take the min</td></tr>
<tr class=done><td>291</td><td><a href="{{ "/p/291.html" | relative_url }}">Maximum sum of non adjacent elements</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">House Robber I: pick a[i]+f(i-2) vs not-pick f(i-1)</td></tr>
<tr class=done><td>290</td><td><a href="{{ "/p/290.html" | relative_url }}">House robber</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">House Robber II (circular): run 0..n-2 and 1..n-1, take the max</td></tr>
<tr class=done><td>2397</td><td><a href="{{ "/p/2397.html" | relative_url }}">Decode Ways</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">decode ways: (s[i]≠0)·ways(i-1) + (valid 2-digit)·ways(i-2)</td></tr>
<tr class=done><td>691</td><td><a href="{{ "/p/691.html" | relative_url }}">Maximum Profit in Job Scheduling</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">job scheduling: sort by end; pick (profit + best job ending ≤ start via binary search) vs skip</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. 2D / grids — move through a matrix<span class="pat-tag">state = (row, col)</span></h2>
<div class="pat-key"><p>State is the cell <code>(r, c)</code> plus any extra (a last-column, or a second walker). You arrive from a fixed set of neighbours; take the best, or sum the counts. Recurse from the destination back to the start, memoize on the coordinates, then keep one or two rows.</p><pre><code>f(r,c): off grid -&gt; 0 (or -INF for “impossible”); start cell -&gt; base
        f(r,c) = best over incoming moves of ( grid[r][c] + f(prev cell) )
count paths: f = f(up) + f(left);  obstacle cell -&gt; 0
space: keep only the previous row</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>292</td><td><a href="{{ "/p/292.html" | relative_url }}">Ninja&#x27;s training</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">f(day, last) = best over tasks ≠ last of points + f(day-1, task)</td></tr>
<tr class=done><td>2795</td><td><a href="{{ "/p/2795.html" | relative_url }}">Grid Unique Paths : DP on Grids (DP8)</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">count: f(r,c) = f(r-1,c) + f(r,c-1); start corner = 1</td></tr>
<tr class=done><td>300</td><td><a href="{{ "/p/300.html" | relative_url }}">Unique paths II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">same count, but an obstacle cell contributes 0</td></tr>
<tr class=done><td>2797</td><td><a href="{{ "/p/2797.html" | relative_url }}">Minimum sum path in the matrix</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">min path sum: f(r,c) = grid[r][c] + min(f(r-1,c), f(r,c-1))</td></tr>
<tr class=done><td>298</td><td><a href="{{ "/p/298.html" | relative_url }}">Minimum Falling Path Sum</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">falling path: min of the 3 cells above (up-left, up, up-right)</td></tr>
<tr class=done><td>299</td><td><a href="{{ "/p/299.html" | relative_url }}">Triangle</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">triangle: fixed top, f(r,c) = a[r][c] + min(f(r+1,c), f(r+1,c+1))</td></tr>
<tr><td>769</td><td><a href="{{ "/p/769.html" | relative_url }}">Ninja and his Friends</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">cherry pickup: two walkers, state (row, col1, col2), 9 move pairs</td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. Subsequences / knapsack — pick or not-pick<span class="pat-tag">the master pattern</span></h2>
<div class="pat-key"><p>The pattern the whole topic rests on. State is <code>(index, target / capacity left)</code>. At each item choose <b>pick</b> (shrink the target; stay on the item if copies are unlimited) or <b>not-pick</b>. Memoize on <code>(i, t)</code>; tabulate as a 2D table; space-optimise to two rows.</p><pre><code>f(i, t): t==0 -&gt; success (1 / true);  i&lt;0 -&gt; (t==0 ? success : fail)
  notPick = f(i-1, t)
  pick    = a[i]&lt;=t ? f(i-1, t-a[i])          // 0/1: move to i-1
                      : (unbounded) f(i, t-a[i])  // stay at i
  f = combine(pick, notPick)      // max / min / sum / OR</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2804</td><td><a href="{{ "/p/2804.html" | relative_url }}">Subset sum equal to target (DP- 14)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">subset sum = target: reach t==0 by pick/not-pick → true</td></tr>
<tr class=done><td>321</td><td><a href="{{ "/p/321.html" | relative_url }}">Partition equal subset sum</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">partition equal subset: subset sum with target = total/2 (odd total → false)</td></tr>
<tr><td>318</td><td><a href="{{ "/p/318.html" | relative_url }}">Count subsets with sum K</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">count subsets with sum K: same recurrence, SUM the branches</td></tr>
<tr><td>317</td><td><a href="{{ "/p/317.html" | relative_url }}">Count partitions with given difference</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">count partitions with difference D: count subsets with sum (total+D)/2</td></tr>
<tr><td>320</td><td><a href="{{ "/p/320.html" | relative_url }}">Partition a set into two subsets with minimum absolute sum difference</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">min abs-diff partition: all reachable sums ≤ total/2, minimise |total−2s|</td></tr>
<tr class=done><td>324</td><td><a href="{{ "/p/324.html" | relative_url }}">Target sum</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">target sum: +/− signs = count partitions with a given difference</td></tr>
<tr class=done><td>315</td><td><a href="{{ "/p/315.html" | relative_url }}">0 and 1 Knapsack</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">0/1 knapsack: pick (val + f(i-1, w-wt[i])) vs not-pick, maximise</td></tr>
<tr class=done><td>2802</td><td><a href="{{ "/p/2802.html" | relative_url }}">Minimum Coins (DP - 20)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">min coins: unbounded, pick stays at i; minimise count, base reach 0</td></tr>
<tr class=done><td>2801</td><td><a href="{{ "/p/2801.html" | relative_url }}">Coin Change 2 (DP - 22)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">coin change II: unbounded, COUNT the ways to make the amount</td></tr>
<tr><td>325</td><td><a href="{{ "/p/325.html" | relative_url }}">Unbounded knapsack</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">unbounded knapsack: infinite copies → pick keeps index i</td></tr>
<tr><td>2803</td><td><a href="{{ "/p/2803.html" | relative_url }}">Rod Cutting Problem - (DP - 24)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">rod cutting: unbounded knapsack, length = weight, price = value</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. DP on strings — two indices (i, j)<span class="pat-tag">match → diagonal</span></h2>
<div class="pat-key"><p>State is two indices, one per string. If the characters match, consume both and add to the <b>diagonal</b>; otherwise branch and take the best. Memoize on <code>(i, j)</code>; tabulate with a +1 offset so index 0 is the empty prefix; walk the filled table to rebuild the actual string.</p><pre><code>f(i, j): i==0 or j==0 -&gt; base (0, or j / i for edit distance)
  s1[i]==s2[j] -&gt; 1 + f(i-1, j-1)                 // match: take the diagonal
  else         -&gt; best( f(i-1, j), f(i, j-1) [, f(i-1, j-1)] )
substring: reset to 0 on mismatch, track the max cell</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>308</td><td><a href="{{ "/p/308.html" | relative_url }}">Longest common subsequence</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">LCS: match → 1+f(i-1,j-1); else max(f(i-1,j), f(i,j-1))</td></tr>
<tr><td>2799</td><td><a href="{{ "/p/2799.html" | relative_url }}">Print Longest Common Subsequence - (DP - 26)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">print LCS: walk the filled table backwards from (n, m)</td></tr>
<tr class=done><td>309</td><td><a href="{{ "/p/309.html" | relative_url }}">Longest common substring</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">longest common substring: match → 1+diagonal, mismatch → 0; track max</td></tr>
<tr class=done><td>310</td><td><a href="{{ "/p/310.html" | relative_url }}">Longest palindromic subsequence</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">longest palindromic subsequence = LCS of s and reverse(s)</td></tr>
<tr class=done><td>2800</td><td><a href="{{ "/p/2800.html" | relative_url }}">Minimum insertions to make string palindrome - DP-29</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">min insertions to make palindrome = n − longest palindromic subseq</td></tr>
<tr><td>311</td><td><a href="{{ "/p/311.html" | relative_url }}">Minimum insertions or deletions to convert string A to B</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">convert A→B: (n−lcs) deletions + (m−lcs) insertions</td></tr>
<tr><td>313</td><td><a href="{{ "/p/313.html" | relative_url }}">Shortest common supersequence</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">shortest common supersequence: length n+m−lcs; rebuild via the table</td></tr>
<tr class=done><td>306</td><td><a href="{{ "/p/306.html" | relative_url }}">Distinct subsequences</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">distinct subsequences: match → f(i-1,j-1)+f(i-1,j); else f(i-1,j)</td></tr>
<tr class=done><td>307</td><td><a href="{{ "/p/307.html" | relative_url }}">Edit distance</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">edit distance: match → diagonal; else 1 + min(insert, delete, replace)</td></tr>
<tr class=done><td>314</td><td><a href="{{ "/p/314.html" | relative_url }}">Wildcard matching</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">wildcard: &#x27;?&#x27; = any one char; &#x27;*&#x27; = empty f(i-1,j) or one more f(i,j-1)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. DP on stocks — a small state machine<span class="pat-tag">state = holding?</span></h2>
<div class="pat-key"><p>Read it as a state machine over the days: the state is <code>(day, holding a share?, transactions left)</code> and each day you rest or flip by buying / selling. Memoize on those few dimensions; the whole family is one template with extra flags.</p><pre><code>f(i, holding[, cap]): i==n -&gt; 0
  holding: max( sell: price[i] + f(i+1, 0[, cap-1]),  rest: f(i+1, 1[, cap]) )
  else   : max( buy:  -price[i] + f(i+1, 1[, cap]),   rest: f(i+1, 0[, cap]) )
cooldown: after a sell jump to i+2;   fee: subtract it once per transaction</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>301</td><td><a href="{{ "/p/301.html" | relative_url }}">Best time to buy and sell stock</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">one transaction: track min price so far, best (price − min)</td></tr>
<tr class=done><td>302</td><td><a href="{{ "/p/302.html" | relative_url }}">Best time to buy and sell stock II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">unlimited: buy/sell state, pocket every upward step</td></tr>
<tr class=done><td>303</td><td><a href="{{ "/p/303.html" | relative_url }}">Best time to buy and sell stock III</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">at most 2: add a transaction cap to the state</td></tr>
<tr><td>304</td><td><a href="{{ "/p/304.html" | relative_url }}">Best time to buy and sell stock IV</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">at most K: same template, cap runs 0..K</td></tr>
<tr><td>56</td><td><a href="{{ "/p/56.html" | relative_url }}">Best Time to Buy and Sell Stock with Cooldown</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">with cooldown: after selling, skip a day (jump to i+2)</td></tr>
<tr><td>305</td><td><a href="{{ "/p/305.html" | relative_url }}">Best time to buy and sell stock with transaction fees</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">with fee: unlimited, subtract the fee once per transaction</td></tr>
</tbody></table></section>
<section class="pat" id="pat-6">
<h2>6. DP on LIS — longest increasing subsequence<span class="pat-tag">carry the prev index</span></h2>
<div class="pat-key"><p>A subsequence that must strictly increase. The DP form carries the previously picked index: take <code>a[i]</code> only if it beats <code>a[prev]</code>. The O(n log n) form keeps a <code>tails</code> array and binary-searches. <code>dp[i]</code> = longest ending at <code>i</code> is what the variants extend.</p><pre><code>f(i, prev): i==n -&gt; 0
  notPick = f(i+1, prev)
  pick    = (prev&lt;0 || a[i]&gt;a[prev]) ? 1 + f(i+1, i) : 0
  f = max(pick, notPick)
patience: for x, replace first tail &gt;= x (else append); len(tails) = LIS</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2851</td><td><a href="{{ "/p/2851.html" | relative_url }}">Longest Increasing Subsequence - (DP-43)</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">LIS: dp[i]=1+max(dp[j]) for j&amp;lt;i, a[j]&amp;lt;a[i]; or patience O(n log n)</td></tr>
<tr><td>851</td><td><a href="{{ "/p/851.html" | relative_url }}">Print Longest Increasing Subsequence</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">print LIS: keep parent[] while filling dp, walk it back</td></tr>
<tr><td>603</td><td><a href="{{ "/p/603.html" | relative_url }}">Largest Divisible Subset</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">largest divisible subset: sort, LIS where a[i] % a[j] == 0</td></tr>
<tr><td>640</td><td><a href="{{ "/p/640.html" | relative_url }}">Longest String Chain</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">longest string chain: sort by length, predecessor = drop one char</td></tr>
<tr><td>633</td><td><a href="{{ "/p/633.html" | relative_url }}">Longest Bitonic Subsequence</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">longest bitonic: LIS from left + LIS from right, combine at each i</td></tr>
<tr class=done><td>780</td><td><a href="{{ "/p/780.html" | relative_url }}">Number of Longest Increasing Subsequences</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">number of LIS: carry length dp[i] AND a count cnt[i]</td></tr>
<tr class=done><td>698</td><td><a href="{{ "/p/698.html" | relative_url }}">Maximum Sum Increasing Subsequence</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">max-sum increasing subseq: maximise the sum, not the length</td></tr>
</tbody></table></section>
<section class="pat" id="pat-7">
<h2>7. Partition / MCM — try every split<span class="pat-tag">loop k in (i, j)</span></h2>
<div class="pat-key"><p>You cannot fix one split up front, so try <b>every</b> partition point and let recursion solve the pieces. State is an interval <code>(i, j)</code>; loop <code>k</code> across it and combine <code>[i, k]</code> with <code>[k+1, j]</code> plus the cost of joining. Memoize on <code>(i, j)</code>.</p><pre><code>f(i, j): i &gt;= j -&gt; base (0)
  best = INF / -INF
  for k in i..j:
      best = opt(best, f(i, k) + f(k+1, j) + costOfSplittingAt(k))
  return best</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>327</td><td><a href="{{ "/p/327.html" | relative_url }}">Matrix chain multiplication</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">MCM (memoized): f(i,j)=min over k of f(i,k)+f(k+1,j)+p[i-1]·p[k]·p[j]</td></tr>
<tr class=done><td>2806</td><td><a href="{{ "/p/2806.html" | relative_url }}">Matrix Chain Multiplication - Bottom-Up - (DP-49)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">MCM bottom-up: same recurrence tabulated, i high→low, j low→high</td></tr>
<tr class=done><td>328</td><td><a href="{{ "/p/328.html" | relative_url }}">Minimum cost to cut the stick</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">cut the stick: pad cuts with 0 and n; piece cost = its length; try every cut</td></tr>
<tr><td>326</td><td><a href="{{ "/p/326.html" | relative_url }}">Burst balloons</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">burst balloons: k = LAST balloon burst in (i,j), gain a[i-1]·a[k]·a[j+1]</td></tr>
<tr><td>276</td><td><a href="{{ "/p/276.html" | relative_url }}">Different Ways to Evaluate a Boolean Expression</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">boolean parenthesization: split at each operator, combine true/false counts</td></tr>
<tr><td>329</td><td><a href="{{ "/p/329.html" | relative_url }}">Palindrome partitioning II</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">palindrome partition II: min cuts, f(i)=min 1+f(j+1) if s[i..j] palindrome</td></tr>
<tr><td>2854</td><td><a href="{{ "/p/2854.html" | relative_url }}">Palindrome Partitioning (MCM Variation)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">same palindrome min-cuts, written as a front partition over (i, j)</td></tr>
<tr class=done><td>810</td><td><a href="{{ "/p/810.html" | relative_url }}">Partition Array for Maximum Sum</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">partition for max sum: try last group length 1..k, fill with max×len</td></tr>
<tr><td>1004</td><td><a href="{{ "/p/1004.html" | relative_url }}">Super Egg Drop</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">super egg drop: try floor k, worst of break f(e-1,k-1) / survive f(e,n-k)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-8">
<h2>8. DP on squares &amp; rectangles<span class="pat-tag">best shape ending here</span></h2>
<div class="pat-key"><p>DP straight on the matrix, where the state at <code>(i, j)</code> is the best square (or histogram) that <b>ends</b> there. A <code>1</code> cell extends the smallest of its three neighbours; rectangles reduce to “largest rectangle in a histogram” run once per row.</p><pre><code>squares: m[i][j]==1 ? dp[i][j] = 1 + min(up, left, up-left) : 0;  answer = sum of all dp
rectangle: build a heights[] histogram per row, run max-histogram-area each row</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>2395</td><td><a href="{{ "/p/2395.html" | relative_url }}">Count Square Submatrices with All Ones - (DP-56)</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">count square submatrices: dp[i][j]=1+min(up,left,diag); sum every cell</td></tr>
<tr class=done><td>2860</td><td><a href="{{ "/p/2860.html" | relative_url }}">Maximum Rectangle Area with all 1&#x27;s - (DP-55)</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">maximal rectangle of 1s: per-row histogram → largest rectangle in histogram</td></tr>
</tbody></table></section>
