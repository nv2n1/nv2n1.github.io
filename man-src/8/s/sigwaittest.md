---
title: "sigwaittest(8)"
name: "sigwaittest"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sigwaittest/"
description: "sigwaittest – Start two threads or fork two processes and measure the latency between sending and receiving a signal"
---

<p># SPDX-License-Identifier: GPL-2.0-only</p><h2>NAME</h2>
<p><b>sigwaittest</b> - Start two threads or fork two processes and measure the latency between sending and receiving a signal</p> <h2>SYNTAX</h2>
<p>sigwaittest [-a|--affinity PROC] [-b|--breaktrace USEC] [-d|--distance DIST] [-D|--duration TIME] [-f|--fork [OPT]] [-i|--interval INTV] [--json FILENAME] [-l|--loops LOOPS] [-p|--prio PRIO] [-t|--threads [NUM]]</p> <h2>DESCRIPTION</h2>
<p>The program <b>sigwaittest</b> starts two threads or, optionally, forks two processes that are synchronized via signals and measures the latency between sending a signal and returning from sigwait().</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --affinity[=PROC]</b></dt> 
<dd>Run on processor number PROC. If PROC is not specified, run on current processor.</dd> 
<dt><b>-b, --breaktrace=USEC</b></dt> 
<dd>Send break trace command when latency &gt; USEC. This is a debugging option to control the latency tracer in the realtime preemption patch. It is useful to track down unexpected large latencies of a system.</dd> 
<dt><b>-d, --distance=DIST</b></dt> 
<dd>Set the distance of thread intervals in microseconds (default is 500 us). When cyclictest is called with the -t option and more than one thread is created, then this distance value is added to the interval of the threads: Interval(thread N) = Interval(thread N-1) + DIST</dd> 
<dt><b>-D, --duration=TIME</b></dt> 
<dd>Specify a length for the test run. <br/> Append 'm', 'h', or 'd' to specify minutes, hours or days.</dd> 
<dt><b>-f, --fork[=OPT]</b></dt> 
<dd>Instead of creating threads (which is the default), fork new processes</dd> 
<dt><b>-i, --interval=INTV</b></dt> 
<dd>Set the base interval of the thread(s) in microseconds (default is 1000 us). This sets the interval of the first thread. See also -d.</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd> 
<dt><b>-l, --loops=LOOPS</b></dt> 
<dd>Set the number of loops. The default is 0 (endless). This option is useful for automated tests with a given number of test cycles. sigwaittest is stopped once the number of timer intervals has been reached.</dd> 
<dt><b>-p, --prio=PRIO</b></dt> 
<dd>Set the priority of the process.</dd> 
<dt><b>-t, --threads[=NUM]</b></dt> 
<dd>Set the number of test threads (default is 1, if this option is not given). If NUM is specified, create NUM test threads. If NUM is not specified, NUM is set to the number of available CPUs.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example was running on a 4-way CPU:</p>

<pre># sigwaittest -a -t -p99 -i100 -d25 -l1000000
#0: ID11510, P99, CPU0, I100; #1: ID11511, P99, CPU0, Cycles 1000000
#2: ID11512, P98, CPU1, I125; #3: ID11513, P98, CPU1, Cycles 817484
#4: ID11514, P97, CPU2, I150; #5: ID11515, P97, CPU2, Cycles 668213
#6: ID11516, P96, CPU3, I175; #7: ID11517, P96, CPU3, Cycles 597344
#1 -&gt; #0, Min    1, Cur    2, Avg    3, Max   30
#3 -&gt; #2, Min    1, Cur   26, Avg    3, Max   42
#5 -&gt; #4, Min    1, Cur   46, Avg    4, Max   67
#7 -&gt; #6, Min    1, Cur    2, Avg    3, Max   74</pre> <h2>AUTHORS</h2>
<p>Carsten Emde &lt;C.Emde@osadl.org&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-kill/">kill</a>(2), <a href="/docs/linux/man/3-sigwait/">sigwait</a>(3)</p>
