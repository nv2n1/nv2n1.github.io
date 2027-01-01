---
title: "line(8)"
name: "line"
section: "8"
letter: "l"
url: "/docs/linux/man/8-line/"
description: "line – cache line size"
---

<p>line – cache line size</p> <h2>SYNOPSIS</h2>
<pre><code>line [ -M &lt;len&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>line</b> tries to determine the cache line size in bytes of the largest cache which is smaller than <i>len</i> bytes.</p>
<p><b>line</b> creates pointer chains which access the first word on each cache line on a page (randomly meandering through all the lines in a page before jumping to the next page). It measures the average memory latency for a variety of line sizes, starting with a line size of one word. When it finds an increase in the average latency that is significantly larger than the latency for the smaller line size then it assumes that it has found the line size.</p>
<p>This algorithm works because for line sizes less than the true line size, at least two <b>line</b> cache lines fit in the space of a true cache line. Since that cache line will be accessed twice, the first access will cause an expensive cache miss, while the second access will be a cache hit. Once the <b>line</b> cache line is equal to the true cache line size, then all accesses will cause cache misses.</p> <h2>BUGS</h2>
<p><b>line</b> is an experimental benchmark, but it seems to work well on most systems.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), tlb(8), cache(8), par_mem(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
