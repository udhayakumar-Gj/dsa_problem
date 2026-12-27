---
title: "Revise: Greedy Algorithms"
description: "Pattern-first revision guide for Greedy Algorithms from Striver's A2Z / SDE / Blind-75 sheets."
---
<p class="crumbs"><a href="{{ '/' | relative_url }}">Topics</a> › <a href="{{ '/revise/' | relative_url }}">Revise</a> › <span>Greedy Algorithms</span></p>
<h1>Revise — Greedy Algorithms</h1>
<p class="revise-blurb">Grouped by the technique you reach for, straight from your revise notes. Greedy means: make the <b>locally best choice, commit, never reconsider</b> — and it is only correct when that local choice is <b>safe</b>, i.e. an exchange argument shows no better solution is blocked. The craft is almost entirely in <b>which key you sort by</b>: end time for scheduling, value/weight for knapsack, deadline or profit for jobs. When the best choice keeps changing as you scan, a <b>heap</b> keeps it current. Each card has the template and a one-line trigger; click a problem for the full walkthrough.</p>
<p class="revise-stat">19 problems across 5 patterns · 9 solved.</p>
<div class="atglance"><h2>Patterns in this guide</h2><ol>
<li><a href="#pat-1">Interval scheduling — sort, then one sweep</a> <span class="glance-tag">earliest end wins</span> <span class="glance-n">6</span></li>
<li><a href="#pat-2">Order by a key — ratio, deadline, service time</a> <span class="glance-tag">sort then take</span> <span class="glance-n">4</span></li>
<li><a href="#pat-3">Allocation &amp; change — give the smallest that fits</a> <span class="glance-tag">two sorted pointers</span> <span class="glance-n">4</span></li>
<li><a href="#pat-4">Heap-assisted greedy — defer the choice</a> <span class="glance-tag">pick the best so far, later</span> <span class="glance-n">2</span></li>
<li><a href="#pat-5">Reach &amp; jump — track the farthest</a> <span class="glance-tag">one running bound</span> <span class="glance-n">3</span></li>
</ol></div>
<div class="tipbox"><h2>Tips</h2><ul>
<li>The whole game is the <b>sort key</b>. Scheduling → sort by <b>end time</b>; knapsack → by <b>value/weight</b>; jobs → by <b>deadline / profit</b>. Get the key right and the loop is trivial.</li>
<li>Greedy is not always correct. Before trusting it, give a one-line <b>exchange argument</b>: swapping in the greedy choice never makes the answer worse. If you can’t, suspect <b>DP</b> instead.</li>
<li>“Earliest finishing time wins” is the canonical interval move — it leaves the most room for everything after it. Take it, then skip everything that overlaps.</li>
<li>When the locally best choice keeps changing as you scan, stash candidates in a <b>heap</b> and pull the best only when forced (furthest building: min-heap of climbs; refueling: max-heap of tanks passed).</li>
<li>Constraints against <b>both</b> neighbours (Candy) need <b>two sweeps</b>: left→right, then right→left, taking the max at each index.</li>
<li>For reachability (jump game), track a single number — the <b>farthest index reachable</b> so far — instead of simulating every individual jump.</li>
</ul></div>
<div class="pitbox"><h2>Common mistakes</h2><ul>
<li>Sorting by the wrong key: interval selection by <b>start</b> (not end) over-counts; fractional knapsack by value alone or weight alone misses the <b>ratio</b>.</li>
<li>Assuming greedy solves <b>0/1 knapsack</b> or min-coins with arbitrary denominations — those need <b>DP</b>. Greedy coins is correct only for a canonical currency system.</li>
<li>Non-overlapping intervals: the answer is <b>removals = n − kept</b>. Count what you keep (earliest end), don’t try to count removals directly and flip the sign.</li>
<li>Min platforms: sort arrivals and departures <b>separately</b> and sweep with two pointers; comparing <code>arr[i]</code> with <code>dep[i]</code> of the same train is wrong.</li>
<li>Jump Game II off-by-one: bump the jump count when you reach the <b>end of the current range</b>, not on every index you step over.</li>
<li>Valid parenthesis with <code>*</code>: a single counter can’t do it — carry a <code>(low, high)</code> range of possible open counts, clamp <code>low</code> at 0, and fail if <code>high</code> goes negative.</li>
<li>Lemonade change: always give back the <b>largest</b> bills first (a $10 before two $5s), or you strand yourself with no small change later.</li>
</ul></div>
<section class="pat" id="pat-1">
<h2>1. Interval scheduling — sort, then one sweep<span class="pat-tag">earliest end wins</span></h2>
<div class="pat-key"><p>Nearly every interval problem is: sort (by <b>end</b> for selection, by <b>start</b> for merging), then a single linear pass. Earliest-finish-first is the exchange-argument-safe move for “fit the most”; counting overlaps gives rooms/platforms.</p><pre><code>select (max non-overlap): sort by END;  take if start &gt;= lastEnd; lastEnd = end
merge / overlap:          sort by START; if start &lt;= curEnd: curEnd=max(curEnd,end) else close
min rooms / platforms:    sort starts &amp; ends; +1 on a start, -1 on an end; track the peak</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>549</td><td><a href="{{ "/p/549.html" | relative_url }}">N meetings in one room</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">N meetings in one room: sort by end time, greedily take a meeting whose start is after the last end</td></tr>
<tr><td>709</td><td><a href="{{ "/p/709.html" | relative_url }}">Meeting Rooms</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">meeting rooms (can attend all?): sort by start, false if any meeting starts before the previous ends</td></tr>
<tr class=done><td>550</td><td><a href="{{ "/p/550.html" | relative_url }}">Non-overlapping Intervals</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">non-overlapping intervals: sort by end, keep the earliest-finishing; removals = n − kept</td></tr>
<tr class=done><td>712</td><td><a href="{{ "/p/712.html" | relative_url }}">Merge Intervals</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">merge intervals: sort by start, extend the current interval while they overlap, else start a new one</td></tr>
<tr class=done><td>546</td><td><a href="{{ "/p/546.html" | relative_url }}">Insert Interval</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">insert interval: copy those before, merge everything overlapping the new one, copy those after</td></tr>
<tr class=done><td>548</td><td><a href="{{ "/p/548.html" | relative_url }}">Minimum number of platforms required for a railway</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward">✓</td><td class="cue">min platforms: sort arrivals &amp; departures separately; +1 per arrival, −1 per departure, track the peak</td></tr>
</tbody></table></section>
<section class="pat" id="pat-2">
<h2>2. Order by a key — ratio, deadline, service time<span class="pat-tag">sort then take</span></h2>
<div class="pat-key"><p>Sort by the quantity that makes the local choice safe, then take in that order: value/weight for fractional knapsack, profit (into the latest free deadline slot) for jobs, shortest burst for SJF. Eviction problems pick by a time key too.</p><pre><code>fractional knapsack: sort by value/weight desc; take whole items, a fraction of the last
job sequencing:      sort by profit desc; place each job in the latest free slot &lt;= its deadline
SJF:                 sort by burst time; total waiting = prefix sums of the sorted times</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr><td>489</td><td><a href="{{ "/p/489.html" | relative_url }}">Fractional Knapsack</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">fractional knapsack: sort by value/weight, take whole items then a fraction of the last</td></tr>
<tr class=done><td>547</td><td><a href="{{ "/p/547.html" | relative_url }}">Job sequencing Problem</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, GeeksforGeeks">✓</td><td class="cue">job sequencing: sort by profit desc; put each job in the latest empty slot on or before its deadline</td></tr>
<tr><td>551</td><td><a href="{{ "/p/551.html" | relative_url }}">Shortest Job First</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">shortest job first: serve the shortest burst first; average wait = prefix sums of sorted times</td></tr>
<tr><td>2859</td><td><a href="{{ "/p/2859.html" | relative_url }}">Program for Least Recently Used (LRU) Page Replacement Algorithm</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell"></td><td class="cue">LRU page replacement: on a miss evict the least-recently-used page; a hit moves to most-recent</td></tr>
</tbody></table></section>
<section class="pat" id="pat-3">
<h2>3. Allocation &amp; change — give the smallest that fits<span class="pat-tag">two sorted pointers</span></h2>
<div class="pat-key"><p>Hand out the smallest resource that does the job so the big ones stay available. Cookies, coins and change all take the just-enough or largest local choice; Candy needs two sweeps because each child must beat <b>both</b> neighbours.</p><pre><code>assign cookies: sort children &amp; cookies; feed a child when the cookie &gt;= its greed
coin change (canonical): take as many of the largest coin &lt;= remaining as possible, then descend
candy: start all 1; L-&gt;R if r&gt;l give r=l+1; R-&gt;L if l&gt;r take max(cur, r+1)</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>2834</td><td><a href="{{ "/p/2834.html" | relative_url }}">Assign Cookies</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on LeetCode">✓</td><td class="cue">assign cookies: sort both; give each child the smallest remaining cookie that meets its greed</td></tr>
<tr><td>319</td><td><a href="{{ "/p/319.html" | relative_url }}">Minimum coins</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">minimum coins: repeatedly take the largest denomination &lt;= the remaining amount (canonical currency)</td></tr>
<tr><td>543</td><td><a href="{{ "/p/543.html" | relative_url }}">Lemonade Change</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell"></td><td class="cue">lemonade change: give change with the largest bills first so small bills stay available</td></tr>
<tr><td>544</td><td><a href="{{ "/p/544.html" | relative_url }}">Candy</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">candy: two passes, left-to-right then right-to-left, take the max so each child beats both neighbours</td></tr>
</tbody></table></section>
<section class="pat" id="pat-4">
<h2>4. Heap-assisted greedy — defer the choice<span class="pat-tag">pick the best so far, later</span></h2>
<div class="pat-key"><p>When the best choice depends on what you have already seen, don’t commit early — stash the options in a heap and pull the best one the moment you are forced to. Both classics spend a scarce resource on the biggest need. (Both live in your revise doc but not the repo sheet, so they link out.)</p><pre><code>refuel: drive on; push each station’s fuel to a MAX-heap; out of gas -&gt; pop the biggest, ++stops
furthest building: push each positive climb to a MIN-heap of size #ladders; the overflow (smallest climb)
                   is paid in bricks; stop when bricks run out</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class="ext"><td>—</td><td><a href="https://leetcode.com/problems/minimum-number-of-refueling-stops/" target="_blank" rel="noopener">Minimum Number of Refueling Stops ↗</a></td><td></td><td class="done-cell"></td><td class="cue">drive as far as you can; when out of fuel, greedily burn the largest tank you have already passed (max-heap) <span class="ext-tag">(LeetCode, not in the sheet)</span></td></tr>
<tr class="ext"><td>—</td><td><a href="https://leetcode.com/problems/furthest-building-you-can-reach/" target="_blank" rel="noopener">Furthest Building You Can Reach ↗</a></td><td></td><td class="done-cell"></td><td class="cue">spend ladders on the biggest climbs (min-heap); pay the smallest overflow climb with bricks, stop when bricks run out <span class="ext-tag">(LeetCode, not in the sheet)</span></td></tr>
</tbody></table></section>
<section class="pat" id="pat-5">
<h2>5. Reach &amp; jump — track the farthest<span class="pat-tag">one running bound</span></h2>
<div class="pat-key"><p>Reachability greedily tracks a single frontier — the farthest index you can reach — rather than trying each jump. The parenthesis checker is the same idea on a count: keep the range of possible open brackets.</p><pre><code>jump I:  farthest = max(farthest, i + a[i]); if i &gt; farthest: unreachable
jump II: at the range end (i == curEnd): ++jumps; curEnd = farthest
valid (*) : low/high open count; “*” -&gt; low--, high++; low=max(low,0); fail if high &lt; 0</code></pre></div>
<table class="prob-table"><thead><tr><th>ID</th><th>Problem</th><th>Diff</th><th title="Solved">✓</th><th>How to recognise / the move</th></tr></thead><tbody>
<tr class=done><td>542</td><td><a href="{{ "/p/542.html" | relative_url }}">Jump Game - I</a></td><td><span class="badge badge-easy">Easy</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">jump game I: track the farthest reachable index; stuck the moment your position passes it</td></tr>
<tr class=done><td>595</td><td><a href="{{ "/p/595.html" | relative_url }}">Jump Game II</a></td><td><span class="badge badge-medium">Medium</span></td><td class="done-cell" title="Solved on takeUforward, LeetCode">✓</td><td class="cue">jump game II: BFS by ranges — bump the jump count each time you exhaust the current reach</td></tr>
<tr><td>545</td><td><a href="{{ "/p/545.html" | relative_url }}">Valid Paranthesis Checker</a></td><td><span class="badge badge-hard">Hard</span></td><td class="done-cell"></td><td class="cue">valid parenthesis checker: carry a low/high open-bracket range for &quot;*&quot;; ok if low can return to 0</td></tr>
</tbody></table></section>
