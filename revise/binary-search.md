---
title: "Revise: Binary Search"
description: "Pattern-first revision guide for Binary Search from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Binary Search</span></p>
<h1>Revise — Binary Search</h1>
<p class="revise-blurb">Grouped by the technique you reach for, following the binary-search track of your revise doc. Every problem is the same loop — repeatedly halve a <b>monotonic</b> search space until it collapses — so the real skill is spotting what is sorted and deciding what to test at the middle. Two moves carry most of it: on a sorted array, <b>lower bound</b> (first index with <code>a[i] &gt;= x</code>) and <b>upper bound</b> (first with <code>a[i] &gt; x</code>) give search, floor/ceil and counts; when the array isn’t sorted, <b>binary-search on the answer</b> — guess a value, write a feasibility check, and shrink the range. Each card has the template and a one-line trigger; click a problem for the full walkthrough.</p>
<p class="revise-stat">32 problems across 6 patterns · 27 solved.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">BS on a sorted array — the two bounds</a> <span class="glance-tag">the alphabet</span> <span class="glance-n">7</span></li>
<li><a href="#pat-2">BS on a rotated array — find the sorted half</a> <span class="glance-tag">which half is sorted?</span> <span class="glance-n">4</span></li>
<li><a href="#pat-3">BS on a broken shape — single element &amp; peaks</a> <span class="glance-tag">local comparison</span> <span class="glance-n">2</span></li>
<li><a href="#pat-4">BS on the answer — guess &amp; check</a> <span class="glance-tag">the big one</span> <span class="glance-n">12</span></li>
<li><a href="#pat-5">BS on a 2D matrix</a> <span class="glance-tag">flatten or stair-step</span> <span class="glance-n">5</span></li>
<li><a href="#pat-6">Median / kth of two sorted arrays — partition</a> <span class="glance-tag">partition the halves</span> <span class="glance-n">2</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>Fix <b>one</b> loop convention and keep it: closed <code>[lo, hi]</code> with <code>while lo&lt;=hi</code> and moves <code>lo=mid+1</code> / <code>hi=mid-1</code> is the safest. Never mix a half-open update into it.</li>
<li>Compute the middle as <code>lo + (hi - lo) / 2</code>, not <code>(lo + hi) / 2</code> — the sum can overflow <code>int</code> for large bounds.</li>
<li>Keep <b>lower bound</b> and <b>upper bound</b> in your head as primitives: first <code>a[i] &gt;= x</code> and first <code>a[i] &gt; x</code>. Floor, ceil, first/last occurrence and counts are all one of the two.</li>
<li>Array not sorted, but the answer is a number with a <b>monotonic yes/no</b>? That is <b>BS on the answer</b>: set <code>lo</code>/<code>hi</code> to the extreme possible answers and search for the boundary where feasibility flips.</li>
<li>For “minimise the maximum” / “maximise the minimum” (cows, pages, painters, ship capacity), the feasibility check is a quick greedy sweep that counts groups or placements for the guessed value.</li>
<li>Rotated array: <b>one half is always sorted</b>. Identify it from the three endpoints, test whether the target falls inside it, and recurse into the right half.</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>Infinite loop from a bad update: with <code>while lo&lt;=hi</code> you must step past mid; with <code>while lo&lt;hi</code> and <code>hi=mid</code>, make sure <code>lo=mid+1</code> so the range always shrinks.</li>
<li>Overflow in the midpoint: <code>(lo+hi)/2</code> can wrap. Always <code>lo+(hi-lo)/2</code> (and widen to <code>long</code> when values, not indices, are the search space).</li>
<li>Lower vs upper bound differ only by <code>&gt;=</code> vs <code>&gt;</code>. Swapping them silently turns floor into ceil and first-occurrence into last.</li>
<li>BS on the answer: get the <b>range</b> right. For min-of-max problems <code>lo</code> = the largest single element (one group must hold it) and <code>hi</code> = the total sum (one group holds everything).</li>
<li>The feasibility function must be truly <b>monotonic</b> in the guess — if it flips back and forth, binary search returns nonsense. Confirm “works for x ⇒ works for every looser x” before coding.</li>
<li>Rotated array with <b>duplicates</b>: when <code>a[lo]==a[mid]==a[hi]</code> you can’t tell which half is sorted — shrink both ends by one, degrading to O(n) in the worst case.</li>
<li>Median / kth of two arrays: binary-search the <b>shorter</b> array and guard the partition borders with <code>-∞</code> / <code>+∞</code> so an empty left or right side doesn’t index out of range.</li>
<li>Returning <code>mid</code> instead of the boundary: for bound-style searches the answer is usually <code>lo</code> (or the saved <code>ans</code>) after the loop, not the last <code>mid</code>. Check on a 1- and 2-element input.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. BS on a sorted array — the two bounds<span class="pat-tag">the alphabet</span></h2>
<div class="pat-key"><p>The whole topic grows from one loop. <b>Lower bound</b> = first index with <code>a[i] &gt;= x</code>; <b>upper bound</b> = first with <code>a[i] &gt; x</code>. Search, insert position, floor/ceil, first/last occurrence and counts are each one of those two with a small tweak.</p><pre><code>search: while lo&lt;=hi: mid=lo+(hi-lo)/2; a[mid]==x -&gt; found; a[mid]&lt;x -&gt; lo=mid+1 else hi=mid-1
lowerBound(x): first i with a[i]&gt;=x     // on a[mid]&gt;=x: ans=mid, hi=mid-1
upperBound(x): first i with a[i]&gt;x
count(x) = upperBound(x) - lowerBound(x)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>81</td><td><a href="{{ "/p/81.html" | relative_url }}">Search X in sorted array</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">plain binary search: compare mid, go left or right</td></tr>
<tr class=done><td>80</td><td><a href="{{ "/p/80.html" | relative_url }}">Lower Bound</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">lower bound: first index with a[i] &gt;= x</td></tr>
<tr class=done><td>82</td><td><a href="{{ "/p/82.html" | relative_url }}">Upper Bound</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">upper bound: first index with a[i] &gt; x</td></tr>
<tr class=done><td>89</td><td><a href="{{ "/p/89.html" | relative_url }}">Search insert position</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">search-insert position = lower bound of x</td></tr>
<tr><td>86</td><td><a href="{{ "/p/86.html" | relative_url }}">Floor and Ceil in Sorted Array</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">floor = last a[i] &lt;= x; ceil = first a[i] &gt;= x (the lower bound)</td></tr>
<tr class=done><td>85</td><td><a href="{{ "/p/85.html" | relative_url }}">First and last occurrence</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">first &amp; last occurrence = lowerBound(x) and upperBound(x) - 1</td></tr>
<tr class=done><td>229</td><td><a href="{{ "/p/229.html" | relative_url }}">Count Occurrences in a Sorted Array</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">count of x = upperBound(x) - lowerBound(x)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. BS on a rotated array — find the sorted half<span class="pat-tag">which half is sorted?</span></h2>
<div class="pat-key"><p>A rotation leaves <b>one half still sorted</b>. Read it off from <code>a[lo]</code>, <code>a[mid]</code>, <code>a[hi]</code>; if the target lies inside the sorted half, search it, otherwise search the other half. The minimum sits at the single “drop”, and its index is the rotation count.</p><pre><code>if a[lo]&lt;=a[mid]:              // left half sorted
   a[lo]&lt;=x&lt;a[mid] ? hi=mid-1 : lo=mid+1
else:                          // right half sorted
   a[mid]&lt;x&lt;=a[hi] ? lo=mid+1 : hi=mid-1
min: step toward the unsorted half; index of min = how many rotations</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>87</td><td><a href="{{ "/p/87.html" | relative_url }}">Search in rotated sorted array-I</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">rotated search I (distinct): find the sorted half, then pick the side</td></tr>
<tr class=done><td>88</td><td><a href="{{ "/p/88.html" | relative_url }}">Search in rotated sorted array-II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">rotated search II (duplicates): a[lo]==a[mid]==a[hi] -&gt; shrink both ends</td></tr>
<tr class=done><td>83</td><td><a href="{{ "/p/83.html" | relative_url }}">Find minimum in Rotated Sorted Array</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">find minimum: move toward the unsorted half (the drop)</td></tr>
<tr><td>84</td><td><a href="{{ "/p/84.html" | relative_url }}">Find out how many times the array is rotated</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">rotation count = index of the minimum element</td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. BS on a broken shape — single element &amp; peaks<span class="pat-tag">local comparison</span></h2>
<div class="pat-key"><p>No global sort, but a local rule still halves the space. In a sorted array of pairs, the <b>parity</b> of the index tells you which side the lone element is on. For a peak, compare <code>a[mid]</code> with its neighbour and walk uphill.</p><pre><code>single element: pairs line up (even, odd); past the lone one the parity flips -&gt; go to the broken side
peak: a[mid]&gt;a[mid+1] ? hi=mid (peak is here/left) : lo=mid+1 (it still rises to the right)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2770</td><td><a href="{{ "/p/2770.html" | relative_url }}">Single element in a Sorted Array</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">single element: before the lone one, pairs start at even indices — BS on parity</td></tr>
<tr class=done><td>75</td><td><a href="{{ "/p/75.html" | relative_url }}">Find peak element</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">peak element: if a[mid] &lt; a[mid+1] go right (uphill), else go left</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. BS on the answer — guess &amp; check<span class="pat-tag">the big one</span></h2>
<div class="pat-key"><p>When the array isn’t sorted but the answer is a number with a <b>monotonic</b> <code>feasible(x)</code>, binary-search the value. Set <code>lo</code>/<code>hi</code> to the smallest/largest possible answer, write the feasibility check, and shrink toward the boundary. Every “minimise the max” / “maximise the min” problem is this shape.</p><pre><code>lo, hi = minPossible, maxPossible
while lo&lt;=hi:
   mid = lo+(hi-lo)/2
   feasible(mid) ? (ans=mid, hi=mid-1)   // try to do better
                 : lo=mid+1
return ans   // the first/last value where feasible flips</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>92</td><td><a href="{{ "/p/92.html" | relative_url }}">Find square root of a number</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">square root: largest m with m*m &lt;= n</td></tr>
<tr class=done><td>91</td><td><a href="{{ "/p/91.html" | relative_url }}">Find Nth root of a number</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">nth root: largest m with m^n &lt;= x (mind overflow)</td></tr>
<tr><td>93</td><td><a href="{{ "/p/93.html" | relative_url }}">Find the smallest divisor</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">smallest divisor: smallest d with sum(ceil(a[i]/d)) &lt;= limit</td></tr>
<tr class=done><td>94</td><td><a href="{{ "/p/94.html" | relative_url }}">Koko eating bananas</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">Koko bananas: smallest speed k with hours(k) &lt;= H</td></tr>
<tr class=done><td>95</td><td><a href="{{ "/p/95.html" | relative_url }}">Minimum days to make M bouquets</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">M bouquets: smallest day where you can cut M bouquets</td></tr>
<tr><td>161</td><td><a href="{{ "/p/161.html" | relative_url }}">Capacity to Ship Packages Within D Days</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">ship within D days: smallest capacity with days(cap) &lt;= D</td></tr>
<tr class=done><td>600</td><td><a href="{{ "/p/600.html" | relative_url }}">Kth Missing Positive Number</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">kth missing positive: BS on index, missing before i = a[i] - (i+1)</td></tr>
<tr class=done><td>73</td><td><a href="{{ "/p/73.html" | relative_url }}">Aggressive Cows</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode, GeeksforGeeks">✓</td><td class="cue">aggressive cows: largest min-distance that still places all cows</td></tr>
<tr class=done><td>74</td><td><a href="{{ "/p/74.html" | relative_url }}">Book Allocation Problem</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode, GeeksforGeeks">✓</td><td class="cue">book allocation: smallest max-pages so students needed &lt;= m</td></tr>
<tr class=done><td>79</td><td><a href="{{ "/p/79.html" | relative_url }}">Split array - largest sum</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">split array largest sum: smallest max-subarray-sum with &lt;= k parts</td></tr>
<tr class=done><td>805</td><td><a href="{{ "/p/805.html" | relative_url }}">Painter&#x27;s Partition</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">painter&#x27;s partition: smallest time so painters needed &lt;= k</td></tr>
<tr class=done><td>78</td><td><a href="{{ "/p/78.html" | relative_url }}">Minimize Max Distance to Gas Station</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">gas stations: smallest max gap achievable with k extra stations (BS on reals)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. BS on a 2D matrix<span class="pat-tag">flatten or stair-step</span></h2>
<div class="pat-key"><p>Two shapes. If every row continues the previous one (fully sorted), treat the grid as a single array of length <code>m*n</code> and BS once, mapping <code>mid</code> to <code>(mid/n, mid%n)</code>. If only rows and columns are sorted, <b>stair-step</b> from a corner. Row/column questions reduce to a per-row binary search.</p><pre><code>fully sorted: one BS over m*n, cell = grid[mid/n][mid%n]
row+col sorted: start top-right; x&lt;cell -&gt; left (col--), x&gt;cell -&gt; down (row++)
row with max 1s: lowerBound(1) in each row; fewest zeros wins</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>66</td><td><a href="{{ "/p/66.html" | relative_url }}">Find row with maximum 1&#x27;s</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">row with max 1s: lowerBound(1) per row, keep the earliest</td></tr>
<tr class=done><td>69</td><td><a href="{{ "/p/69.html" | relative_url }}">Search in a 2D matrix</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">search 2D matrix (fully sorted): one BS over m*n, map mid to (r, c)</td></tr>
<tr class=done><td>68</td><td><a href="{{ "/p/68.html" | relative_url }}">Search in 2D matrix - II</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">search 2D matrix II (row+col sorted): stair-step from the top-right corner</td></tr>
<tr class=done><td>65</td><td><a href="{{ "/p/65.html" | relative_url }}">Find Peak Element - II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">peak in 2D: BS on columns, take the row-max of mid, climb to the bigger neighbour</td></tr>
<tr class=done><td>67</td><td><a href="{{ "/p/67.html" | relative_url }}">Matrix Median</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">matrix median: BS on value, count elements &lt;= mid across rows (per-row upperBound)</td></tr>
</tbody></table></section>
<section class="pat" id="pat-6">
<h2>6. Median / kth of two sorted arrays — partition<span class="pat-tag">partition the halves</span></h2>
<div class="pat-key"><p>Don’t merge. Binary-search a cut in the <b>shorter</b> array; the cut in the other is fixed by how many elements the combined left half needs. Slide the cut until <code>maxLeft &lt;= minRight</code> across both, then the border values give the median (or the kth element). Use <code>-∞</code>/<code>+∞</code> for the empty sides.</p><pre><code>cut1 in [0..m] on the shorter arr;  cut2 = half - cut1
l1=a[cut1-1] r1=a[cut1]   l2=b[cut2-1] r2=b[cut2]    // -INF / +INF at the ends
l1&lt;=r2 and l2&lt;=r1 ? answer is at the border : (l1&gt;r2 ? move cut1 left : move it right)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>77</td><td><a href="{{ "/p/77.html" | relative_url }}">Median of 2 sorted arrays</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">median of two sorted: partition so both left halves hold the smaller half</td></tr>
<tr class=done><td>2767</td><td><a href="{{ "/p/2767.html" | relative_url }}">Kth element of 2 sorted arrays</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on GeeksforGeeks">✓</td><td class="cue">kth of two sorted: same partition, with half = k</td></tr>
</tbody></table></section>
