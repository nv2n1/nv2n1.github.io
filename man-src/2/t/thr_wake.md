---
title: "thr_wake(2)"
name: "thr_wake"
section: "2"
letter: "t"
url: "/docs/linux/man/2-thr_wake/"
description: "thr_wake – wake up the suspended thread"
---

<p><code>thr_wake</code> – wake up the suspended thread</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/thr.h&gt;
int
thr_wake(long id);</code></pre><h2>DESCRIPTION</h2>
<p>This function is intended for implementing threading. Normal applications should use <a href="/docs/linux/man/3-pthread_cond_timedwait/">pthread_cond_timedwait</a>(3) together with <a href="/docs/linux/man/3-pthread_cond_broadcast/">pthread_cond_broadcast</a>(3) for typical safe suspension with cooperation of the thread being suspended, or pthread_suspend_np(3) and pthread_resume_np(3) in some specific situations, instead.</p>
<p>Passing the thread identifier of the calling thread (see thr_self(2)) to <code>thr_wake</code>() sets a thread's flag to cause the next signal-interruptible sleep of that thread in the kernel to fail immediately with the <code>EINTR</code> error. The flag is cleared by an interruptible sleep attempt or by a call to thr_suspend(2). This is used by the system threading library to implement cancellation.</p>
<p>If <var>id</var> is not equal to the current thread identifier, the specified thread is woken up if suspended by the thr_suspend system call. If the thread is not suspended at the time of the <code>thr_wake</code> call, the wake is remembered and the next attempt of the thread to suspend itself with the thr_suspend(2) results in immediate return with success. Only one wake is remembered.</p> <h2>RETURN VALUES</h2>
<p>The <code>thr_wake</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>thr_wake</code>() operation returns these errors:</p>
<dl> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The specified thread was not found or does not belong to the process of the calling thread.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ps/">ps</a>(1), thr_self(2), thr_suspend(2), <a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a>(3), pthread_resume_np(3), pthread_suspend_np(3)</p> <h2>STANDARDS</h2>
<p>The <code>thr_suspend</code>() system call is non-standard and is used by 1:1 Threading Library (libthr, -lthr) to implement IEEE Std 1003.1-2001 (“POSIX.1”) pthread(3) functionality.</p>
