---
title: "tlb(8)"
name: "tlb"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tlb/"
description: "tlb – TLB size and latency benchmark"
---

<p>tlb – TLB size and latency benchmark</p> <h2>SYNOPSIS</h2>
<pre><code>tlb [ -L &lt;line size&gt; ] [ -M &lt;len&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tlb</b> tries to determine the size, in pages, of the TLB. The largest amount of memory it will examine is <i>len</i> bytes.</p>
<p><b>tlb</b> compares the memory latency for two different pointer chains. The two chains occupy the same amount of cache space, but they stress the memory subsystem differently. The first chain accesses one word per page, while the second chain randomly jumps through all the lines on a page before jumping to the next page. When all of the pointers reside in the cache (which is the usual case), and all of the pages for the first chain reside in the TLB, then the average memory latencies should be identical. Assuming there is a fixed size TLB, then at some point the number of pages accessed by the first page will be larger than the TLB. At this point the average latency for each memory access for the first chain will be a cache hit plus some fraction of a TLB miss.</p>
<p>Once the TLB boundary is located <b>tlb</b> reports the TLB miss latency as the TLB latency for twice as many pages as the TLB can hold.</p> <h2>BUGS</h2>
<p><b>tlb</b> is an experimental benchmark, but it seems to work well on most systems. However, if a processor has a TLB hierarchy <b>tlb</b> only finds the top level TLB.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), line(8), cache(8), par_mem(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
