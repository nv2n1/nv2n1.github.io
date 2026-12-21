---
title: "pthread_yield(3)"
name: "pthread_yield"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_yield/"
description: "pthread_yield – yield the processor"
---

<p>pthread_yield – yield the processor</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;pthread.h&gt;
[[deprecated]] int pthread_yield(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>Note</b>: This function is deprecated; see below.</p>
<p><b>pthread_yield</b>() causes the calling thread to relinquish the CPU. The thread is placed at the end of the run queue for its static priority and another thread is scheduled to run. For further details, see <b><a href="/docs/linux/man/2-sched_yield/">sched_yield</a></b>(2)</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_yield</b>() returns 0; on error, it returns an error number.</p> <h2>ERRORS</h2>
<p>On Linux, this call always succeeds (but portable and future-proof applications should nevertheless handle a possible error return).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_yield ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On Linux, this function is implemented as a call to <b><a href="/docs/linux/man/2-sched_yield/">sched_yield</a></b>(2).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Deprecated since glibc 2.34. Use the standardized <b><a href="/docs/linux/man/2-sched_yield/">sched_yield</a></b>(2) instead.</p> <h2>NOTES</h2>
<p><b>pthread_yield</b>() is intended for use with real-time scheduling policies (i.e., <b>SCHED_FIFO</b> or <b>SCHED_RR</b>). Use of <b>pthread_yield</b>() with nondeterministic scheduling policies such as <b>SCHED_OTHER</b> is unspecified and very likely means your application design is broken.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sched_yield/">sched_yield</a></b>(2), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
