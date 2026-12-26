---
title: "Revise: Arrays"
description: "Pattern-first revision guide for Arrays from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Arrays</span></p>
<h1>Revise — Arrays</h1>
<p class="revise-blurb">Grouped by the technique you reach for, not by difficulty, following the arrays section of your revise doc. Three moves cover most of it: <b>one pass carrying a running state</b> (a max, a count, Kadane's sum); <b>a hash map or prefix sum</b> to turn an O(n²) scan into O(n); and <b>sort, then two pointers</b> once order helps. The rest are specific tricks — the array indexing itself, counting across a merge sort, the matrix drills — worth memorising cold. Each card has the template and a one-line trigger; click a problem for the full walkthrough.</p>
<p class="revise-stat">55 problems across 12 patterns · 42 solved.</p>
<p class="revise-fund"><b>Fundamentals first:</b> <a href="{{ "/p/41.html" | relative_url }}">Linear Search</a> · <a href="{{ "/p/38.html" | relative_url }}">Largest Element</a> · <a href="{{ "/p/2764.html" | relative_url }}">Remove duplicates from Sorted array</a>.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">Linear scan / running state</a> <span class="glance-tag">track as you go</span> <span class="glance-n">10</span></li>
<li><a href="#pat-2">In-place rearrange &amp; rotation</a> <span class="glance-tag">overwrite in place</span> <span class="glance-n">6</span></li>
<li><a href="#pat-3">Hashing — seen-set &amp; lookups</a> <span class="glance-tag">remember what you saw</span> <span class="glance-n">3</span></li>
<li><a href="#pat-4">Prefix sum + hash map</a> <span class="glance-tag">running sum, stored</span> <span class="glance-n">5</span></li>
<li><a href="#pat-5">Cancellation tricks (voting &amp; xor)</a> <span class="glance-tag">pairs cancel</span> <span class="glance-n">3</span></li>
<li><a href="#pat-6">Index as hash / cyclic</a> <span class="glance-tag">the array indexes itself</span> <span class="glance-n">3</span></li>
<li><a href="#pat-7">Sliding window</a> <span class="glance-tag">grow right, shrink left</span> <span class="glance-n">12</span></li>
<li><a href="#pat-8">Sorting + two pointers</a> <span class="glance-tag">sort, then converge</span> <span class="glance-n">4</span></li>
<li><a href="#pat-9">Matrix</a> <span class="glance-tag">walk the 2-D grid</span> <span class="glance-n">3</span></li>
<li><a href="#pat-10">Intervals</a> <span class="glance-tag">sort by start, sweep</span> <span class="glance-n">1</span></li>
<li><a href="#pat-11">Divide &amp; conquer (count across the merge)</a> <span class="glance-tag">merge-sort counting</span> <span class="glance-n">2</span></li>
<li><a href="#pat-12">Arrangement / math</a> <span class="glance-tag">construct by rule</span> <span class="glance-n">3</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>Reach for the simplest pass first: can you answer in <b>one scan with a running variable</b>? Most “easy / medium” array problems are exactly that — don’t sort if you don’t have to.</li>
<li>Stuck at O(n²) over pairs or subarray sums? Add a <b>hash map</b>: store what you’ve seen and look up the <b>complement</b>. <b>Prefix sum + map</b> is the subarray-sum workhorse.</li>
<li>Once the array is (or can be) <b>sorted</b>, think <b>two pointers</b> — move the one that brings you closer to the target. It collapses a nested loop into one pass.</li>
<li>Values in <code>1..n</code>? The array can <b>index itself</b>: negate a slot as a “seen” flag, or run Floyd’s cycle on <code>i → a[i]</code> — O(1) extra space.</li>
<li>Rotate an array = <b>three reversals</b>; rotate a matrix = <b>transpose then reverse each row</b>. Memorise these two, they recur everywhere.</li>
<li>Counting pairs across a sorted order (inversions, reverse pairs) → piggyback on <b>merge sort</b> and count during the merge, O(n log n) not O(n²).</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>Overflow: a sum of ints can blow past <code>int</code> range (<b>prefix sums</b>, 3-sum targets, <code>n(n+1)/2</code>). Use <code>long</code>.</li>
<li>Rotation off-by-one: take <code>k %= n</code> first, or you reverse out of bounds when <code>k ≥ n</code>.</li>
<li>3-sum / 4-sum: <b>skip duplicate values</b> for every pointer (the fixed index and both <code>l</code>/<code>r</code>) or you emit the same tuple repeatedly.</li>
<li>Prefix-sum count: seed the map with <code>{0: 1}</code> (prefix 0 seen once) or you miss subarrays that start at index 0. For the <b>longest-length</b> variant, store only the <b>first</b> index of each prefix.</li>
<li>Kadane on an all-negative array: initialise <code>best = a[0]</code>, not 0, or you wrongly return 0.</li>
<li>Majority-II: a candidate that survives voting still needs a <b>second pass to verify</b> it really exceeds n/3 — voting only shortlists two.</li>
<li>Dutch-flag: after swapping with <code>high</code> do <b>not</b> advance <code>mid</code> (the value swapped in is unexamined); after swapping with <code>low</code>, advance both.</li>
<li>Set-matrix-zeroes via the first row/col as flags: handle <b>column 0 with its own flag</b>, since cell (0,0) can’t encode both a zero row and a zero column.</li>
<li>Find-the-duplicate with Floyd: keep the array <b>unmodified</b> with values in 1..n — the answer is the cycle <b>entry</b>, not the meeting point.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. Linear scan / running state<span class="pat-tag">track as you go</span></h2>
<div class="pat-key"><p>One pass (left to right, or right to left) carrying a running best / count / sum. O(n) time, O(1) space — no sort, no extra array. Most easy-to-medium array problems are this and nothing more.</p><pre><code>best = seed
for x in a:
  update running state from x      // count, max, sum...
  best = better(best, running)      // commit the answer so far</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>41</td><td><a href="{{ "/p/41.html" | relative_url }}">Linear Search</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">scan until you hit the target, else return -1</td></tr>
<tr><td>38</td><td><a href="{{ "/p/38.html" | relative_url }}">Largest Element</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">one pass, keep the max seen</td></tr>
<tr><td>43</td><td><a href="{{ "/p/43.html" | relative_url }}">Second Largest Element</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">track largest and second-largest together in one pass (no sort)</td></tr>
<tr class=done><td>379</td><td><a href="{{ "/p/379.html" | relative_url }}">Check if the Array is Sorted II</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">compare each adjacent pair a[i-1] &lt;= a[i], fail fast</td></tr>
<tr class=done><td>42</td><td><a href="{{ "/p/42.html" | relative_url }}">Maximum Consecutive Ones</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">count the run of 1s, reset to 0 on a zero</td></tr>
<tr class=done><td>30</td><td><a href="{{ "/p/30.html" | relative_url }}">Leaders in an Array</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">scan from the right, keep the max-so-far</td></tr>
<tr class=done><td>29</td><td><a href="{{ "/p/29.html" | relative_url }}">Kadane&#x27;s Algorithm</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">Kadane: running sum; drop it to 0 when it turns negative</td></tr>
<tr><td>2761</td><td><a href="{{ "/p/2761.html" | relative_url }}">Print subarray with maximum subarray sum (extended version of above problem)</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">Kadane, but remember start/end whenever the sum restarts</td></tr>
<tr class=done><td>2798</td><td><a href="{{ "/p/2798.html" | relative_url }}">Stock Buy and Sell</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">track the min price so far; profit = price - min</td></tr>
<tr class=done><td>24</td><td><a href="{{ "/p/24.html" | relative_url }}">Maximum Product Subarray in an Array</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">carry both max and min products (a negative swaps them)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. In-place rearrange &amp; rotation<span class="pat-tag">overwrite in place</span></h2>
<div class="pat-key"><p>Rearrange the array itself with a <b>write pointer</b> or a few swaps — no second array. Partition by a rule, or reverse in parts to rotate.</p><pre><code>write = 0
for read in 0..n-1:
  if keep(a[read]): a[write++] = a[read]   // compact in place
rotate by k: reverse(0,k-1); reverse(k,n-1); reverse(0,n-1)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2764</td><td><a href="{{ "/p/2764.html" | relative_url }}">Remove duplicates from Sorted array</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">write pointer advances only on a new value</td></tr>
<tr class=done><td>46</td><td><a href="{{ "/p/46.html" | relative_url }}">Move Zeros to End</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">write the non-zeros forward, then fill the tail with 0</td></tr>
<tr class=done><td>2762</td><td><a href="{{ "/p/2762.html" | relative_url }}">Sort an array of 0&#x27;s 1&#x27;s and 2&#x27;s</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">Dutch national flag: low / mid / high three-way partition</td></tr>
<tr class=done><td>34</td><td><a href="{{ "/p/34.html" | relative_url }}">Rearrange array elements by sign</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">place positives at even indices, negatives at odd</td></tr>
<tr class=done><td>40</td><td><a href="{{ "/p/40.html" | relative_url }}">Left Rotate Array by One</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">save a[0], shift everything left, drop it at the end</td></tr>
<tr class=done><td>39</td><td><a href="{{ "/p/39.html" | relative_url }}">Left Rotate Array by K Places</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">reverse [0,k), reverse [k,n), then reverse the whole</td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. Hashing — seen-set &amp; lookups<span class="pat-tag">remember what you saw</span></h2>
<div class="pat-key"><p>Trade space for time: a HashSet / HashMap answers “seen it?” or “how many?” in O(1), turning an O(n²) scan into O(n).</p><pre><code>seen = {}
for x in a:
  if need(x) in seen: return ...     // complement / duplicate
  seen.add(x)                          // or seen[x]++</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>37</td><td><a href="{{ "/p/37.html" | relative_url }}">Two Sum</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">for each x, look up target - x in the map</td></tr>
<tr class=done><td>2392</td><td><a href="{{ "/p/2392.html" | relative_url }}">Contains Duplicate</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">add to a set; a clash means a duplicate</td></tr>
<tr class=done><td>2835</td><td><a href="{{ "/p/2835.html" | relative_url }}">Longest Consecutive Sequence in an Array</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">set; begin a run only where x-1 is absent, then extend upward</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. Prefix sum + hash map<span class="pat-tag">running sum, stored</span></h2>
<div class="pat-key"><p>A subarray sum = <code>prefix[j] - prefix[i]</code>. Carry the running prefix and a map of prefixes seen; the complement gives you the subarray in O(n). The same idea works with <b>xor</b> instead of +.</p><pre><code>sum = 0; seen = {0: -1}   // or {0: 1} when counting
for i, x in enumerate(a):
  sum += x
  check (sum - K) in seen    // longest length, or a count
  record sum -> i   // first index only, for length</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2836</td><td><a href="{{ "/p/2836.html" | relative_url }}">Longest subarray with given sum K(positives)</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">all positive: a two-pointer window grows and shrinks</td></tr>
<tr class=done><td>564</td><td><a href="{{ "/p/564.html" | relative_url }}">Longest subarray with sum K</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">map the first index of each prefix sum; want prefix - K</td></tr>
<tr><td>605</td><td><a href="{{ "/p/605.html" | relative_url }}">Largest Subarray with Sum 0</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">a prefix sum seen before means a zero-sum stretch between</td></tr>
<tr class=done><td>561</td><td><a href="{{ "/p/561.html" | relative_url }}">Count subarrays with given sum</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">add the count of prefix (sum - K) seen so far</td></tr>
<tr><td>562</td><td><a href="{{ "/p/562.html" | relative_url }}">Count subarrays with given xor K</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">running xor; add the count of (xor ^ K) seen so far</td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. Cancellation tricks (voting &amp; xor)<span class="pat-tag">pairs cancel</span></h2>
<div class="pat-key"><p>Find the odd one out by cancellation. Moore’s voting cancels two <i>different</i> values against each other; xor cancels two <i>equal</i> values to 0. Whatever survives is the answer.</p><pre><code>vote: if cnt==0: cand=x; cnt += (x==cand ? 1 : -1)   // majority > n/2
xor : ans = 0; for x in a: ans ^= x                    // equal pairs vanish</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>22</td><td><a href="{{ "/p/22.html" | relative_url }}">Majority Element-I</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">Moore’s voting: one candidate survives the cancellations</td></tr>
<tr class=done><td>23</td><td><a href="{{ "/p/23.html" | relative_url }}">Majority Element-II</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">at most two can beat n/3: vote for two, then verify</td></tr>
<tr><td>2793</td><td><a href="{{ "/p/2793.html" | relative_url }}">Find the number that appears once, and other numbers twice.</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">xor the whole array; the twice-seen values cancel to 0</td></tr>
</tbody></table></section>
<section class="pat" id="pat-6">
<h2>6. Index as hash / cyclic<span class="pat-tag">the array indexes itself</span></h2>
<div class="pat-key"><p>When values sit in <code>1..n</code>, a value can point at an index. Mark by negating / swapping into place, or treat <code>i → a[i]</code> as a linked list and find its cycle — O(1) extra space.</p><pre><code>mark : for x: a[abs(x)-1] *= -1; a still-positive slot = missing
Floyd: slow=a[slow]; fast=a[a[fast]]; meet; then walk to the entry</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>44</td><td><a href="{{ "/p/44.html" | relative_url }}">Find missing number</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">xor with 1..n, or n(n+1)/2 - sum</td></tr>
<tr class=done><td>465</td><td><a href="{{ "/p/465.html" | relative_url }}">Find the Duplicate Number</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">Floyd’s cycle on i -&gt; a[i]; the cycle entry is the duplicate</td></tr>
<tr class=done><td>21</td><td><a href="{{ "/p/21.html" | relative_url }}">Find the repeating and missing number</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">two equations (sum and sum of squares), or index-marking</td></tr>
</tbody></table></section>
<section class="pat" id="pat-7">
<h2>7. Sliding window<span class="pat-tag">grow right, shrink left</span></h2>
<div class="pat-key"><p>Extend the window with the right edge; while a condition is broken, shrink it from the left; track the best. For “exactly K”, count <code>atMost(K) − atMost(K−1)</code>. A fixed window just adds the new element and drops the one k behind.</p><pre><code>l=0; for r in 0..n-1: add(a[r])
  while broken(): remove(a[l]); l++
  best = max(best, r-l+1)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2857</td><td><a href="{{ "/p/2857.html" | relative_url }}">Longest Substring Without Repeating Characters</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">longest substring without repeating: shrink when a char repeats</td></tr>
<tr class=done><td>930</td><td><a href="{{ "/p/930.html" | relative_url }}">Max Consecutive Ones III</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">max consecutive ones III: longest window with at most K zeros</td></tr>
<tr class=done><td>926</td><td><a href="{{ "/p/926.html" | relative_url }}">Fruit Into Baskets</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">fruit into baskets: longest window with at most 2 distinct</td></tr>
<tr class=done><td>927</td><td><a href="{{ "/p/927.html" | relative_url }}">Longest Repeating Character Replacement</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">longest repeating char replacement: window where len − maxFreq ≤ K</td></tr>
<tr><td>928</td><td><a href="{{ "/p/928.html" | relative_url }}">Longest Substring With At Most K Distinct Characters</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">longest substring with at most K distinct: shrink when distinct &gt; K</td></tr>
<tr class=done><td>988</td><td><a href="{{ "/p/988.html" | relative_url }}">Subarrays with K Different Integers</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">subarrays with K distinct: atMost(K) − atMost(K−1)</td></tr>
<tr class=done><td>923</td><td><a href="{{ "/p/923.html" | relative_url }}">Binary Subarrays With Sum</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">binary subarrays with sum: atMost(goal) − atMost(goal−1)</td></tr>
<tr class=done><td>924</td><td><a href="{{ "/p/924.html" | relative_url }}">Count number of Nice subarrays</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">count nice subarrays: odd numbers, atMost(k) − atMost(k−1)</td></tr>
<tr class=done><td>925</td><td><a href="{{ "/p/925.html" | relative_url }}">Number of Substrings Containing All Three Characters</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">substrings with all three characters: count windows once all present</td></tr>
<tr class=done><td>922</td><td><a href="{{ "/p/922.html" | relative_url }}">Maximum Points You Can Obtain from Cards</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">max points from cards: fixed window of n−k, minimise the middle</td></tr>
<tr class=done><td>931</td><td><a href="{{ "/p/931.html" | relative_url }}">Minimum Window Substring</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">minimum window substring: expand to cover, then shrink to minimise</td></tr>
<tr class=done><td>279</td><td><a href="{{ "/p/279.html" | relative_url }}">Distinct Numbers in Each Subarray</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">distinct numbers in each subarray: fixed window + frequency map</td></tr>
</tbody></table></section>
<section class="pat" id="pat-8">
<h2>8. Sorting + two pointers<span class="pat-tag">sort, then converge</span></h2>
<div class="pat-key"><p>Sort first, then walk two (or more) pointers inward — the sortedness tells you which way to move, replacing a nested loop. The same two-pointer walk also merges two sorted arrays.</p><pre><code>sort(a)
for i:
  l=i+1; r=n-1
  while l<r: s=a[i]+a[l]+a[r]; s<0 -> l++ ; s>0 -> r-- ; else record + skip dups</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>27</td><td><a href="{{ "/p/27.html" | relative_url }}">3 Sum</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">sort; fix one, two pointers on the rest; skip duplicates</td></tr>
<tr><td>28</td><td><a href="{{ "/p/28.html" | relative_url }}">4 Sum</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">sort; fix two, two pointers on the rest; skip duplicates</td></tr>
<tr class=done><td>25</td><td><a href="{{ "/p/25.html" | relative_url }}">Merge two sorted arrays without extra space</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">two pointers from the junction, or the shrinking-gap method</td></tr>
<tr><td>48</td><td><a href="{{ "/p/48.html" | relative_url }}">Union of two sorted arrays</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">merge-walk both sorted arrays, emit each value once</td></tr>
</tbody></table></section>
<section class="pat" id="pat-9">
<h2>9. Matrix<span class="pat-tag">walk the 2-D grid</span></h2>
<div class="pat-key"><p>2-D is just indices with bounds. Shrink four walls for a spiral; transpose then reverse rows to rotate; use row 0 and column 0 as flags to zero out in O(1) space.</p><pre><code>rotate 90°: transpose, then reverse each row
spiral   : top / bottom / left / right walls, peel and shrink</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>33</td><td><a href="{{ "/p/33.html" | relative_url }}">Print the matrix in spiral manner</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">four shrinking walls: top, right, bottom, left</td></tr>
<tr class=done><td>35</td><td><a href="{{ "/p/35.html" | relative_url }}">Rotate matrix by 90 degrees</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">transpose, then reverse each row</td></tr>
<tr class=done><td>911</td><td><a href="{{ "/p/911.html" | relative_url }}">Set Matrix Zeroes</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">use row 0 and column 0 as the zero-flags, O(1) space</td></tr>
</tbody></table></section>
<section class="pat" id="pat-10">
<h2>10. Intervals<span class="pat-tag">sort by start, sweep</span></h2>
<div class="pat-key"><p>Sort by start, then sweep once: extend the current interval while the next one overlaps, otherwise close it and open a new one.</p><pre><code>sort by start
for iv in a:
  if iv.start <= cur.end: cur.end = max(cur.end, iv.end)
  else: output cur; cur = iv</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>715</td><td><a href="{{ "/p/715.html" | relative_url }}">Merge Overlapping Subintervals</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">sort by start, extend the current while the next overlaps</td></tr>
</tbody></table></section>
<section class="pat" id="pat-11">
<h2>11. Divide &amp; conquer (count across the merge)<span class="pat-tag">merge-sort counting</span></h2>
<div class="pat-key"><p>Piggyback on merge sort: while merging two sorted halves, each time a right-side element jumps ahead of left-side ones you have found that many pairs — counting in O(n log n), not O(n²).</p><pre><code>mergeSort(l,r): split; recurse; count while merging
inversion: when a[j] (right) < a[i] (left), add (mid - i + 1)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>20</td><td><a href="{{ "/p/20.html" | relative_url }}">Count Inversions</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">count the left elements still unmerged when a right one is smaller</td></tr>
<tr><td>26</td><td><a href="{{ "/p/26.html" | relative_url }}">Reverse Pairs</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">an extra pass counting a[i] &gt; 2*a[j] before the normal merge</td></tr>
</tbody></table></section>
<section class="pat" id="pat-12">
<h2>12. Arrangement / math<span class="pat-tag">construct by rule</span></h2>
<div class="pat-key"><p>No single template — each is a specific constructive rule worth memorising. Next permutation walks a precise dance; the others build the answer from a formula or from prefix/suffix products.</p><pre><code>next perm: rightmost dip a[i]<a[i+1]; swap with next-greater; reverse the suffix
product-except-self: one prefix-product pass, then one suffix-product pass</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>31</td><td><a href="{{ "/p/31.html" | relative_url }}">Next Permutation</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">rightmost dip, swap with its next-greater, reverse the tail</td></tr>
<tr class=done><td>813</td><td><a href="{{ "/p/813.html" | relative_url }}">Pascal&#x27;s Triangle I</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">each entry is the sum of the two above it (nCr)</td></tr>
<tr class=done><td>2404</td><td><a href="{{ "/p/2404.html" | relative_url }}">Product of Array Except Self</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">prefix products times suffix products, no division</td></tr>
</tbody></table></section>
