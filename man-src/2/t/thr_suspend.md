---
title: "thr_suspend(2)"
name: "thr_suspend"
section: "2"
letter: "t"
url: "/docs/linux/man/2-thr_suspend/"
description: "thr_suspend – suspend the calling thread"
---

<p><code>thr_suspend</code> – suspend the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/thr.h&gt;
int
thr_suspend(struct timespec *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This function is intended for implementing threading. Normal applications should use <a href="/docs/linux/man/3-pthread_cond_timedwait/">pthread_cond_timedwait</a>(3) together with <a href="/docs/linux/man/3-pthread_cond_broadcast/">pthread_cond_broadcast</a>(3) for typical safe suspension with cooperation of the thread being suspended, or pthread_suspend_np(3) and pthread_resume_np(3) in some specific situations, instead.</p>
<p>The <code>thr_suspend</code>() system call puts the calling thread in a suspended state, where it is not eligible for CPU time. This state is exited by another thread calling thr_wake(2), when the time interval specified by <var>timeout</var> has elapsed, or by the delivery of a signal to the suspended thread.</p>
<p>If the <var>timeout</var> argument is <code>NULL</code>, the suspended state can be only terminated by explicit <code>thr_wake</code>() or signal.</p>
<p>If a wake from thr_wake(2) was delivered before the <code>thr_suspend</code> call, the thread is not put into a suspended state. Instead, the call returns immediately without an error.</p>
<p>If a thread previously called thr_wake(2) with its own thread identifier, which resulted in setting the internal kernel flag to immediately abort interruptible sleeps with an <code>EINTR</code> error (see thr_wake(2)), the flag is cleared. As with thr_wake(2) called from another thread, the next <code>thr_suspend</code> call does not result in suspension.</p> <h2>RETURN VALUES</h2>
<p>The <code>thr_suspend</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>thr_suspend</code>() operation returns the following errors:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The memory pointed to by the <var>timeout</var> argument is not valid.</dd> 
<dt>[<code>ETIMEDOUT</code>]</dt> 
<dd>The specified timeout expired.</dd> 
<dt>[<code>ETIMEDOUT</code>]</dt> 
<dd>The <var>timeout</var> argument specified a zero time interval.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>The sleep was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ps/">ps</a>(1), thr_wake(2), pthread_resume_np(3), pthread_suspend_np(3)</p> <h2>STANDARDS</h2>
<p>The <code>thr_suspend</code>() system call is non-standard.</p>
