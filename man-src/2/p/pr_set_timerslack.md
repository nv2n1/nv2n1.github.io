---
title: "PR_SET_TIMERSLACK(2)"
name: "pr_set_timerslack"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_timerslack/"
description: "pr_set_timerslack – set the \"current\" timer slack value for the calling thread"
---

<p>PR_SET_TIMERSLACK – set the &quot;current&quot; timer slack value for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_TIMERSLACK, unsigned long slack);</code></pre><h2>DESCRIPTION</h2>
<p>Each thread has two associated timer slack values: a &quot;default&quot; value, and a &quot;current&quot; value. This operation sets the &quot;current&quot; timer slack value for the calling thread. <i>slack</i> is an unsigned long value in the range [<b>1L</b>, <b>ULONG_MAX</b>]. If the nanosecond value supplied in <i>slack</i> is greater than zero, then the &quot;current&quot; value is set to this value. If <i>slack</i> is <b>0L</b>, the &quot;current&quot; timer slack is reset to the thread's &quot;default&quot; timer slack value.</p>
<p>The &quot;current&quot; timer slack is used by the kernel to group timer expirations for the calling thread that are close to one another; as a consequence, timer expirations for the thread may be up to the specified number of nanoseconds late (but will never expire early). Grouping timer expirations can help reduce system power consumption by minimizing CPU wake-ups.</p>
<p>The timer expirations affected by timer slack are those set by <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2), <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2), <b><a href="/docs/linux/man/2-epoll_pwait/">epoll_pwait</a></b>(2), <b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), and <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) (and thus the library functions implemented via futexes, including <b><a href="/docs/linux/man/3-pthread_cond_timedwait/">pthread_cond_timedwait</a></b>(3), <b><a href="/docs/linux/man/3-pthread_mutex_timedlock/">pthread_mutex_timedlock</a></b>(3), <b><a href="/docs/linux/man/3-pthread_rwlock_timedrdlock/">pthread_rwlock_timedrdlock</a></b>(3), <b><a href="/docs/linux/man/3-pthread_rwlock_timedwrlock/">pthread_rwlock_timedwrlock</a></b>(3), and <b><a href="/docs/linux/man/3-sem_timedwait/">sem_timedwait</a></b>(3)).</p>
<p>Timer slack is not applied to threads that are scheduled under a real-time scheduling policy (see <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2)).</p>
<p>When a new thread is created, the two timer slack values are made the same as the &quot;current&quot; value of the creating thread. Thereafter, a thread can adjust its &quot;current&quot; timer slack value via <b>PR_SET_TIMERSLACK</b>. The &quot;default&quot; value can't be changed. The timer slack values of <b><a href="/docs/linux/man/1-init/">init</a></b>(1) (PID 1), the ancestor of all processes, are 50,000 nanoseconds (50 microseconds). The timer slack value is inherited by a child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), and is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.28.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_get_timerslack/">PR_GET_TIMERSLACK</a></b>(2const), <b><a href="/docs/linux/man/5-proc_pid_timerslack_ns/">proc_pid_timerslack_ns</a></b>(5)</p>
