---

title: "sched_yield(2)"
name: "sched_yield"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sched_yield/"
description: "sched_yield – yield the processor"
---

<p>sched_yield – yield the processor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_yield(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>sched_yield</b>() causes the calling thread to relinquish the CPU. The thread is moved to the end of the queue for its static priority and a new thread gets to run.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sched_yield</b>() returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>In the Linux implementation, <b>sched_yield</b>() always succeeds.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001 (but optional). POSIX.1-2008.</p>
<p>Before POSIX.1-2008, systems on which <b>sched_yield</b>() is available defined <b>_POSIX_PRIORITY_SCHEDULING</b> in <i>&lt;unistd.h&gt;</i>.</p> <h2>CAVEATS</h2>
<p><b>sched_yield</b>() is intended for use with real-time scheduling policies (i.e., <b>SCHED_FIFO</b> or <b>SCHED_RR</b>). Use of <b>sched_yield</b>() with nondeterministic scheduling policies such as <b>SCHED_OTHER</b> is unspecified and very likely means your application design is broken.</p>
<p>If the calling thread is the only thread in the highest priority list at that time, it will continue to run after a call to <b>sched_yield</b>().</p>
<p>Avoid calling <b>sched_yield</b>() unnecessarily or inappropriately (e.g., when resources needed by other schedulable threads are still held by the caller), since doing so will result in unnecessary context switches, which will degrade system performance.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
