---

title: "gettid(2)"
name: "gettid"
section: "2"
letter: "g"
url: "/docs/linux/man/2-gettid/"
description: "gettid – get thread identification"
---

<p>gettid – get thread identification</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;unistd.h&gt;
pid_t gettid(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>gettid</b>() returns the caller's thread ID (TID). In a single-threaded process, the thread ID is equal to the process ID (PID, as returned by <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2)). In a multithreaded process, all threads have the same PID, but each one has a unique TID. For further details, see the discussion of <b>CLONE_THREAD</b> in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, returns the thread ID of the calling thread.</p> <h2>ERRORS</h2>
<p>This call is always successful.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.11, glibc 2.30.</p> <h2>NOTES</h2>
<p>The thread ID returned by this call is not the same thing as a POSIX thread ID (i.e., the opaque value returned by <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3)).</p>
<p>In a new thread group created by a <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) call that does not specify the <b>CLONE_THREAD</b> flag (or, equivalently, a new process created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)), the new process is a thread group leader, and its thread group ID (the value returned by <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2)) is the same as its thread ID (the value returned by <b>gettid</b>()).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-capget/">capget</a></b>(2), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-get_robust_list/">get_robust_list</a></b>(2), <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2), <b><a href="/docs/linux/man/2-ioprio_set/">ioprio_set</a></b>(2), <b><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></b>(2), <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/2-sched_setparam/">sched_setparam</a></b>(2), <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2), <b><a href="/docs/linux/man/2-tgkill/">tgkill</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2)</p>
