---
title: "PR_TASK_PERF_EVENTS_DISABLE(2)"
name: "pr_task_perf_events_disable"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_task_perf_events_disable/"
description: "PR_TASK_PERF_EVENTS_DISABLE, PR_TASK_PERF_EVENTS_ENABLE – disable or enable performance counters attached to the calling process"
---

<p>PR_TASK_PERF_EVENTS_DISABLE, PR_TASK_PERF_EVENTS_ENABLE – disable or enable performance counters attached to the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_TASK_PERF_EVENTS_DISABLE);
int prctl(PR_TASK_PERF_EVENTS_ENABLE);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>PR_TASK_PERF_EVENTS_DISABLE</b></dt> 
<dd>Disable all performance counters attached to the calling process, regardless of whether the counters were created by this process or another process. Performance counters created by the calling process for other processes are unaffected.</dd> 
<dt><b>PR_TASK_PERF_EVENTS_ENABLE</b></dt> 
<dd>The converse of <b>PR_TASK_PERF_EVENTS_DISABLE</b>; enable performance counters attached to the calling process.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.31.</p>
<p>Originally called <b>PR_TASK_PERF_COUNTERS_DISABLE</b> and <b>PR_TASK_PERF_COUNTERS_ENABLE</b>; renamed (retaining the same numerical value) in Linux 2.6.32.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
<p>For more information on performance counters, see the Linux kernel source file <i>tools/perf/design.txt</i>.</p>
