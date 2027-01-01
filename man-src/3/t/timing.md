---
title: "timing(3)"
name: "timing"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timing/"
description: "benchmp, benchmp_getstate, benchmp_interval, start, stop, get_n, set_n, gettime, settime, get_enough, t_overhead, l_overhead – the lmbench timing subsystem"
---

<p>benchmp, benchmp_getstate, benchmp_interval, start, stop, get_n, set_n, gettime, settime, get_enough, t_overhead, l_overhead – the lmbench timing subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include
typedef u_long iter_t;
typedef (*bench_f)(iter_t iterations, void* cookie);
typedef (*support_f)(iter_t iterations, void* cookie);
void benchmp(support_f initialize, bench_f benchmark, support_f cleanup, int enough, int parallel, int warmup, int repetitions, void* cookie);
void* benchmp_getstate();
iter_t benchmp_interval(void* state);
void start(struct timeval *begin);
uint64 stop(struct timeval *begin, struct timeval *end);
uint64 get_n();
void set_n(uint64 n);
uint64 gettime();
void settime(uint64 u);
uint64 get_enough(uint64 enough);
uint64 t_overhead();
double l_overhead();</code></pre><h2>DESCRIPTION</h2>
<p>The single most important element of a good benchmarking system is the quality and reliability of its measurement system. <i>lmbench</i>'s timing subsystem manages the experimental timing process to produce accurate results in the least possible time. <i>lmbench</i> includes methods for measuring and eliminating several factors that influence the accuracy of timing measurements, such as the resolution of the system clock.</p>
<p><i>lmbench</i> gets accurate results by considering clock resolution, auto-sizing the duration of each benchmark, and conducting multiple experiments.</p>
<dl> 
<dt><b>void benchmp(initialize, benchmark, cleanup, enough, parallel, warmup, repetitions, cookie)</b></dt> 
<dd>measures the performance of <i>benchmark</i> repeatedly and reports the median result. <i>benchmp</i> creates <i>parallel</i> sub-processes which run <i>benchmark</i> in parallel. This allows lmbench to measure the system's ability to scale as the number of client processes increases. Each sub-process executes <i>initialize</i> before starting the benchmarking cycle. It will call <i>benchmark</i> several times in order to collect <i>repetitions</i> results. After all the benchmark results have been collected, <i>cleanup</i> is called to cleanup any resources which may have been allocated by <i>initialize</i> or <i>benchmark .</i> <i>cookie</i> is a void pointer to a hunk of memory that can be used to store any parameters or state that is needed by the benchmark.</dd> 
<dt><b>void benchmp_getstate()</b></dt> 
<dd>returns a void pointer to the lmbench-internal state used during benchmarking. The state is not to be used or accessed directly by clients, but rather would be passed into <i>benchmp_interval.</i></dd> 
<dt><b>iter_t benchmp_interval(void* state)</b></dt> 
<dd>returns the number of times the benchmark should execute its benchmark loop during this timing interval. This is used only for weird benchmarks which cannot implement the benchmark body in a function which can return, such as the page fault handler. Please see <i>lat_sig.c</i> for sample usage.</dd> 
<dt><b>void start(struct timeval *begin)</b></dt> 
<dd>starts a timing interval. If <i>begin</i> is non-null, save the start time in <i>begin .</i></dd> 
<dt><b>uint64 stop(struct timeval *begin, struct timeval *end)</b></dt> 
<dd>stops a timing interval, returning the number of elapsed micro-seconds.</dd> 
<dt><b>uint64 get_n()</b></dt> 
<dd>returns the number of times <i>loop_body</i> was executed during the timing interval.</dd> 
<dt><b>void set_n(uint64 n)</b></dt> 
<dd>sets the number of times <i>loop_body</i> was executed during the timing interval.</dd> 
<dt><b>uint64 gettime()</b></dt> 
<dd>returns the number of micro-seconds in the timing interval.</dd> 
<dt><b>void settime(uint64 u)</b></dt> 
<dd>sets the number of micro-seconds in the timing interval.</dd> 
<dt><b>uint64 get_enough(uint64 enough)</b></dt> 
<dd>return the time in micro-seconds needed to accurately measure a timing interval.</dd> 
<dt><b>uint64 t_overhead()</b></dt> 
<dd>return the time in micro-seconds needed to measure time.</dd> 
<dt><b>double l_overhead()</b></dt> 
<dd>return the time in micro-seconds needed to do a simple loop.</dd>
</dl> <h2>VARIABLES</h2>
<p>There are three environment variables that can be used to modify the <i>lmbench</i> timing subsystem: ENOUGH, TIMING_O, and LOOP_O. The environment variables can be used to directly set the results of <b>get_enough ,</b> <b>t_overhead ,</b> and <b>l_overhead .</b> When running a large number of benchmarks, or repeating the same benchmark many times, this can save time by eliminating the necessity of recalculating these values for each run.</p> <h2>FUTURES</h2>
<p>Development of <i>lmbench</i> is continuing.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lmbench(3), reporting(3), <a href="/docs/linux/man/3-results/">results</a>(3).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
