---
title: "bw_mem(8)"
name: "bw_mem"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bw_mem/"
description: "bw_mem – time memory bandwidth"
---

<p>bw_mem – time memory bandwidth</p> <h2>SYNOPSIS</h2>
<pre><code>bw_mem_cp [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] size rd|wr|rdwr|cp|fwr|frd|bzero|bcopy [align]</code></pre><h2>DESCRIPTION</h2>
<p><b>bw_mem</b> allocates twice the specified amount of memory, zeros it, and then times the copying of the first half to the second half. Results are reported in megabytes moved per second.</p>
<p>The size specification may end with ``k'' or ``m'' to mean kilobytes (* 1024) or megabytes (* 1024 * 1024).</p> <h2>OUTPUT</h2>
<p>Output format is <b>&quot;%0.2f %.2f\n&quot;, megabytes, megabytes_per_second</b>, i.e.,</p>
<p><b>8.00 25.33</b></p>
<p>There are nine different memory benchmarks in <b>bw_mem</b>. They each measure slightly different methods for reading, writing or copying data.</p>
<dl> 
<dt><b>rd</b></dt> 
<dd>measures the time to read data into the processor. It computes the sum of an array of integer values. It accesses every fourth word.</dd> 
<dt><b>wr</b></dt> 
<dd>measures the time to write data to memory. It assigns a constant value to each memory of an array of integer values. It accesses every fourth word.</dd> 
<dt><b>rdwr</b></dt> 
<dd>measures the time to read data into memory and then write data to the same memory location. For each element in an array it adds the current value to a running sum before assigning a new (constant) value to the element. It accesses every fourth word.</dd> 
<dt><b>cp</b></dt> 
<dd>measures the time to copy data from one location to another. It does an array copy: dest[i] = source[i]. It accesses every fourth word.</dd> 
<dt><b>frd</b></dt> 
<dd>measures the time to read data into the processor. It computes the sum of an array of integer values.</dd> 
<dt><b>fwr</b></dt> 
<dd>measures the time to write data to memory. It assigns a constant value to each memory of an array of integer values.</dd> 
<dt><b>fcp</b></dt> 
<dd>measures the time to copy data from one location to another. It does an array copy: dest[i] = source[i].</dd> 
<dt><b>bzero</b></dt> 
<dd>measures how fast the system can <i>bzero</i> memory.</dd> 
<dt><b>bcopy</b></dt> 
<dd>measures how fast the system can <i>bcopy</i> data.</dd>
</dl> <h2>MEMORY UTILIZATION</h2>
<p>This benchmark can move up to three times the requested memory. Bcopy will use 2-3 times as much memory bandwidth: there is one read from the source and a write to the destionation. The write usually results in a cache line read and then a write back of the cache line at some later point. Memory utilization might be reduced by 1/3 if the processor architecture implemented ``load cache line'' and ``store cache line'' instructions (as well as ``getcachelinesize'').</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
