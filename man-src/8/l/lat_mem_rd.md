---
title: "lat_mem_rd(8)"
name: "lat_mem_rd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_mem_rd/"
description: "lat_mem_rd – memory read latency benchmark"
---

<p>lat_mem_rd – memory read latency benchmark</p> <h2>SYNOPSIS</h2>
<pre><code>lat_mem_rd [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] size_in_megabytes stride [ stride stride... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_mem_rd</b> measures memory read latency for varying memory sizes and strides. The results are reported in nanoseconds per load and have been verified accurate to within a few nanoseconds on an SGI Indy.</p>
<p>The entire memory hierarchy is measured, including onboard cache latency and size, external cache latency and size, main memory latency, and TLB miss latency.</p>
<p>Only data accesses are measured; the instruction cache is not measured.</p>
<p>The benchmark runs as two nested loops. The outer loop is the stride size. The inner loop is the array size. For each array size, the benchmark creates a ring of pointers that point backward one stride. Traversing the array is done by</p>
<p><b>	p = (char **)*p;</b></p>
<p>in a for loop (the over head of the for loop is not significant; the loop is an unrolled loop 100 loads long).</p>
<p>The size of the array varies from 512 bytes to (typically) eight megabytes. For the small sizes, the cache will have an effect, and the loads will be much faster. This becomes much more apparent when the data is plotted.</p>
<p>Since this benchmark uses fixed-stride offsets in the pointer chain, it may be vulnerable to smart, stride-sensitive cache prefetching policies. Older machines were typically able to prefetch for sequential access patterns, and some were able to prefetch for strided forward access patterns, but only a few could prefetch for backward strided patterns. These capabilities are becoming more widespread in newer processors.</p> <h2>OUTPUT</h2>
<p>Output format is intended as input to <b>xgraph</b> or some similar program (we use a perl script that produces pic input). There is a set of data produced for each stride. The data set title is the stride size and the data points are the array size in megabytes (floating point value) and the load latency over all points in that array.</p> <h2>INTERPRETING THE OUTPUT</h2>
<p>The output is best examined in a graph where you typically get a graph that has four plateaus. The graph should plotted in log base 2 of the array size on the X axis and the latency on the Y axis. Each stride is then plotted as a curve. The plateaus that appear correspond to the onboard cache (if present), external cache (if present), main memory latency, and TLB miss latency.</p>
<p>As a rough guide, you may be able to extract the latencies of the various parts as follows, but you should really look at the graphs, since these rules of thumb do not always work (some systems do not have onboard cache, for example).</p>
<dl> 
<dt>onboard cache</dt> 
<dd>Try stride of 128 and array size of .00098.</dd> 
<dt>external cache</dt> 
<dd>Try stride of 128 and array size of .125.</dd> 
<dt>main memory</dt> 
<dd>Try stride of 128 and array size of 8.</dd> 
<dt>TLB miss</dt> 
<dd>Try the largest stride and the largest array.</dd>
</dl> <h2>BUGS</h2>
<p>This program is dependent on the correct operation of <b>mhz</b>(8). If you are getting numbers that seem off, check that <b>mhz</b>(8) is giving you a clock rate that you believe.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), tlb(8), cache(8), line(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
