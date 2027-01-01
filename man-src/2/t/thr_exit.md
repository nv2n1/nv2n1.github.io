---
title: "thr_exit(2)"
name: "thr_exit"
section: "2"
letter: "t"
url: "/docs/linux/man/2-thr_exit/"
description: "thr_exit – terminate current thread"
---

<p><code>thr_exit</code> – terminate current thread</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/thr.h&gt;
void
thr_exit(long *state);</code></pre><h2>DESCRIPTION</h2>
<p>This function is intended for implementing threading. Normal applications should call <a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a>(3) instead.</p>
<p>The <code>thr_exit</code>() system call terminates the current kernel-scheduled thread.</p>
<p>If the <var>state</var> argument is not <code>NULL</code>, the location pointed to by the argument is updated with an arbitrary non-zero value, and an _umtx_op(2) <code>UMTX_OP_WAKE</code> operation is consequently performed on the location.</p>
<p>Attempts to terminate the last thread in the process are silently ignored. Use _exit(2) syscall to terminate the process.</p> <h2>RETURN VALUES</h2>
<p>The function does not return a value. A return from the function indicates that the calling thread was the last one in the process.</p> <h2>SEE ALSO</h2>
<p>_exit(2), thr_kill(2), thr_kill2(2), thr_new(2), thr_self(2), thr_set_name(2), _umtx_op(2), <a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>thr_exit</code>() system call is non-standard and is used by 1:1 Threading Library (libthr, -lthr) to implement IEEE Std 1003.1-2001 (“POSIX.1”) pthread(3) functionality.</p>
