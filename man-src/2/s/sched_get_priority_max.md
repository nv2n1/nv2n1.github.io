---

title: "sched_get_priority_max(2)"
name: "sched_get_priority_max"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sched_get_priority_max/"
description: "sched_get_priority_max, sched_get_priority_min – get static priority range"
---

<p>sched_get_priority_max, sched_get_priority_min – get static priority range</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_get_priority_max(int policy);
int sched_get_priority_min(int policy);</code></pre><h2>DESCRIPTION</h2>
<p><b>sched_get_priority_max</b>() returns the maximum priority value that can be used with the scheduling algorithm identified by <i>policy</i>. <b>sched_get_priority_min</b>() returns the minimum priority value that can be used with the scheduling algorithm identified by <i>policy</i>. Supported <i>policy</i> values are <b>SCHED_FIFO</b>, <b>SCHED_RR</b>, <b>SCHED_OTHER</b>, <b>SCHED_BATCH</b>, <b>SCHED_IDLE</b>, and <b>SCHED_DEADLINE</b>. Further details about these policies can be found in <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p>
<p>Processes with numerically higher priority values are scheduled before processes with numerically lower priority values. Thus, the value returned by <b>sched_get_priority_max</b>() will be greater than the value returned by <b>sched_get_priority_min</b>().</p>
<p>Linux allows the static priority range 1 to 99 for the <b>SCHED_FIFO</b> and <b>SCHED_RR</b> policies, and the priority 0 for the remaining policies. Scheduling priority ranges for the various policies are not alterable.</p>
<p>The range of scheduling priorities may vary on other POSIX systems, thus it is a good idea for portable applications to use a virtual priority range and map it to the interval given by <b>sched_get_priority_max</b>() and <b>sched_get_priority_min</b>(). POSIX.1 requires a spread of at least 32 between the maximum and the minimum values for <b>SCHED_FIFO</b> and <b>SCHED_RR</b>.</p>
<p>POSIX systems on which <b>sched_get_priority_max</b>() and <b>sched_get_priority_min</b>() are available define <b>_POSIX_PRIORITY_SCHEDULING</b> in <i>&lt;unistd.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sched_get_priority_max</b>() and <b>sched_get_priority_min</b>() return the maximum/minimum priority value for the named scheduling policy. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The argument <i>policy</i> does not identify a defined scheduling policy.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sched_getaffinity/">sched_getaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_getparam/">sched_getparam</a></b>(2), <b><a href="/docs/linux/man/2-sched_getscheduler/">sched_getscheduler</a></b>(2), <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_setparam/">sched_setparam</a></b>(2), <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
