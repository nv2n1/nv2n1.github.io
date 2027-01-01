---
title: "thr_self(2)"
name: "thr_self"
section: "2"
letter: "t"
url: "/docs/linux/man/2-thr_self/"
description: "thr_self – return thread identifier for the calling thread"
---

<p><code>thr_self</code> – return thread identifier for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/thr.h&gt;
int
thr_self(long *id);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>thr_self</code>() system call stores the system-wide thread identifier for the current kernel-scheduled thread in the variable pointed by the argument <var>id</var>.</p>
<p>The thread identifier is an integer in the range from <code>PID_MAX + 2</code> (10002) to <code>INT_MAX</code>. The thread identifier is guaranteed to be unique at any given time, for each running thread in the system. After the thread exits, the identifier may be reused.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>thr_self</code>() will return zero, otherwise -1 is returned, and <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>thr_self</code>() operation may return the following errors:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The memory pointed to by the <var>id</var> argument is not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>thr_exit(2), thr_kill(2), thr_kill2(2), thr_new(2), thr_set_name(2), _umtx_op(2), pthread_getthreadid_np(3), <a href="/docs/linux/man/3-pthread_self/">pthread_self</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>thr_self</code>() system call is non-standard and is used by 1:1 Threading Library (libthr, -lthr) to implement IEEE Std 1003.1-2001 (“POSIX.1”) pthread(3) functionality.</p>
