---
title: "reporting(3)"
name: "reporting"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reporting/"
description: "milli, micro, nano, mb, kb – the lmbench reporting subsystem"
---

<p>milli, micro, nano, mb, kb – the lmbench reporting subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include ``lmbench.h''
void milli(char *s, uint64 n)
void micro(char *s, uint64 n)
void nano(char *s, uint64 n)
void mb(uint64 bytes)
void kb(uint64 bytes)</code></pre><h2>DESCRIPTION</h2>
<p>Creating benchmarks using the <i>lmbench</i> timing harness is easy. Since it is so easy to measure performance using <i>lmbench</i>, it is possible to quickly answer questions that arise during system design, development, or tuning. For example, image processing</p>
<p>There are two attributes that are critical for performance, latency and bandwidth, and <i>lmbench</i>'s timing harness makes it easy to measure and report results for both. The measurement interface, <b>benchmp</b> is the same, but the reporting functions are different. Latency is usually important for frequently executed operations, and bandwidth is usually important when moving large chunks of data.</p>
<dl> 
<dt><b>void	milli(char *s, uint64 n)</b></dt> 
<dd>print out the time per operation in milli-seconds. <i>n</i> is the number of operations during the timing interval, which is passed as a parameter because each <i>loop_body</i> can contain several operations.</dd> 
<dt><b>void	micro(char *s, uint64 n)</b></dt> 
<dd>print the time per opertaion in micro-seconds.</dd> 
<dt><b>void	nano(char *s, uint64 n)</b></dt> 
<dd>print the time per operation in nano-seconds.</dd> 
<dt><b>void	mb(uint64 bytes)</b></dt> 
<dd>print the bandwidth in megabytes per second.</dd> 
<dt><b>void	kb(uint64 bytes)</b></dt> 
<dd>print the bandwidth in kilobytes per second.</dd>
</dl> <h2>FUTURES</h2>
<p>Development of <i>lmbench</i> is continuing.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lmbench(3), timing(3), <a href="/docs/linux/man/3-results/">results</a>(3)</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
