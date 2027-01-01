---
title: "adjtime(2)"
name: "adjtime"
section: "2"
letter: "a"
url: "/docs/linux/man/2-adjtime/"
description: "adjtime – correct the time to allow synchronization of the system clock"
---

<p><code>adjtime</code> – correct the time to allow synchronization of the system clock</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
int
adjtime(const struct timeval *delta, struct timeval *olddelta);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>adjtime</code>() system call makes small adjustments to the system time, as returned by <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2), advancing or retarding it by the time specified by the timeval <var>delta</var>. If <var>delta</var> is negative, the clock is slowed down by incrementing it more slowly than normal until the correction is complete. If <var>delta</var> is positive, a larger increment than normal is used. The skew used to perform the correction is generally a fraction of one percent. Thus, the time is always a monotonically increasing function. A time correction from an earlier call to <code>adjtime</code>() may not be finished when <code>adjtime</code>() is called again. If <var>olddelta</var> is not a null pointer, the structure pointed to will contain, upon return, the number of microseconds still to be corrected from the earlier call.</p>
<p>This call may be used by time servers that synchronize the clocks of computers in a local area network. Such time servers would slow down the clocks of some machines and speed up the clocks of others to bring them to the average network time.</p>
<p>The <code>adjtime</code>() system call is restricted to the super-user.</p> <h2>RETURN VALUES</h2>
<p>The <code>adjtime</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>adjtime</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>An argument points outside the process's allocated address space.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process's effective user ID is not that of the super-user.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-date/">date</a>(1), <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2), timed(8), timedc(8)</p>
<p><cite>R. Gusella and S. Zatti, TSP: The Time Synchronization Protocol for UNIX 4.3BSD.</cite></p> <h2>HISTORY</h2>
<p>The <code>adjtime</code>() system call appeared in 4.3BSD.</p>
