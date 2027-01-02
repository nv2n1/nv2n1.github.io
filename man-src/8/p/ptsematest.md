---
title: "ptsematest(8)"
name: "ptsematest"
section: "8"
letter: "p"
url: "/docs/linux/man/8-ptsematest/"
description: "ptsematest – Start two threads and measure the latency of interprocess communication with POSIX mutex."
---

<p># SPDX-License-Identifier: GPL-2.0-or-later</p><h2>NAME</h2>
<p><b>ptsematest</b> - Start two threads and measure the latency of interprocess communication with POSIX mutex.</p> <h2>SYNOPSIS</h2>
<pre><code>ptsematest [-a|--affinity [PROC]] [-b|--breaktrace USEC] [-d|--distance DIST] [-D|--duration TIME] [-h|--help] [-i|--interval INTV] [--json FILENAME] [-l|--loops LOOPS] [-p|--prio PRIO] [-q|--quiet] [-S|--smp] [-t|--threads [NUM]]</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>ptsematest</b> starts two threads that are synchronized via pthread_mutex_unlock()/pthread_mutex_lock() and measures the latency between releasing and getting the lock.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --affinity[=PROC]</b></dt> 
<dd>Run on processor number PROC. If PROC is not specified, run on current processor.</dd> 
<dt><b>-b, --breaktrace=USEC</b></dt> 
<dd>Send break trace command when latency &gt; USEC. This is a debugging option to control the latency tracer in the realtime preemption patch. It is useful to track down unexpected large latencies of a system.</dd> 
<dt><b>-d, --distance=DIST</b></dt> 
<dd>Set the distance of thread intervals in microseconds (default is 500 us). When cyclictest is called with the -t option and more than one thread is created, then this distance value is added to the interval of the threads: Interval(thread N) = Interval(thread N-1) + DIST</dd> 
<dt><b>-D, --duration=TIME</b></dt> 
<dd>Specify a length for the test run. <br/> Append 'm', 'h', or 'd' to specify minutes, hours or days.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help message.</dd> 
<dt><b>-i, --interval=INTV</b></dt> 
<dd>Set the base interval of the thread(s) in microseconds (default is 1000 us). This sets the interval of the first thread. See also -d.</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd> 
<dt><b>-l, --loops=LOOPS</b></dt> 
<dd>Set the number of loops. The default is 0 (endless). This option is useful for automated tests with a given number of test cycles. ptsematest is stopped once the number of timer intervals has been reached.</dd> 
<dt><b>-p, --prio=PRIO</b></dt> 
<dd>Set the priority of the process.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Print a summary only on exit. Useful for automated tests, where only the summary output needs to be captured.</dd> 
<dt><b>-S, --smp</b></dt> 
<dd>SMP testing: options -a -t and same priority</dd> 
<dt><b>-t, --threads[=NUM]</b></dt> 
<dd>Set the number of test threads (default is 1, if this option is not given). If NUM is specified, create NUM test threads. If NUM is not specified, NUM is set to the number of available CPUs.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example was running on a 4-way processor:</p>

<pre># ptsematest -a -t -p99 -i100 -d25 -l1000000
#0: ID8672, P99, CPU0, I100; #1: ID8673, P99, CPU0, Cycles 1000000
#2: ID8674, P98, CPU1, I125; #3: ID8675, P98, CPU1, Cycles 811035
#4: ID8676, P97, CPU2, I150; #5: ID8677, P97, CPU2, Cycles 668130
#6: ID8678, P96, CPU3, I175; #7: ID8679, P96, CPU3, Cycles 589423
#1 -&gt; #0, Min    1, Cur    1, Avg    2, Max   11
#3 -&gt; #2, Min    1, Cur    2, Avg    2, Max   13
#5 -&gt; #4, Min    1, Cur    4, Avg    3, Max   12
#7 -&gt; #6, Min    1, Cur    4, Avg    2, Max   12</pre> <h2>AUTHORS</h2>
<p>Carsten Emde &lt;C.Emde@osadl.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-pthread_mutex_lock/">pthread_mutex_lock</a>(3p), <a href="/docs/linux/man/3-pthread_mutex_unlock/">pthread_mutex_unlock</a>(3p)</p>
