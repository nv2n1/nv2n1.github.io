---
title: "FUTEX_WAIT(2)"
name: "futex_wait"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_wait/"
description: "futex_wait – sleep waiting for a FUTEX_WAKE operation"
---

<p>FUTEX_WAIT – sleep waiting for a FUTEX_WAKE operation</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAIT, uint32_t val,
             const struct timespec *_Nullable timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This operation tests that the value at the futex word pointed to by the address <i>uaddr</i> still contains the expected value <i>val</i>, and if so, then sleeps waiting for a <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) operation on the futex word.</p>
<p>The load of the value of the futex word is an atomic memory access (i.e., using atomic machine instructions of the respective architecture). This load, the comparison with the expected value, and starting to sleep are performed atomically and totally ordered with respect to other futex operations on the same futex word.</p>
<p>If the thread starts to sleep, it is considered a waiter on this futex word. If the futex value does not match <i>val</i>, then the call fails immediately with the error <b>EAGAIN</b>.</p>
<p>The purpose of the comparison with the expected value is to prevent lost wake-ups. If another thread changed the value of the futex word after the calling thread decided to block based on the prior value, and if the other thread executed a <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) operation (or similar wake-up) after the value change and before this <b>FUTEX_WAIT</b> operation, then the calling thread will observe the value change and will not start to sleep.</p>
<p>If the <i>timeout</i> is not NULL, the structure it points to specifies a timeout for the wait. (This interval will be rounded up to the system clock granularity, and is guaranteed not to expire early.) If <i>timeout</i> is NULL, the call blocks indefinitely.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>FUTEX_WAIT</b> returns 0 if the caller was woken up. Note that a wake-up can also be caused by common futex usage patterns in unrelated code that happened to have previously used the futex word's memory location (e.g., typical futex-based implementations of Pthreads mutexes can cause this under some conditions). Therefore, callers should always conservatively assume that a return value of 0 can mean a spurious wake-up, and use the futex word's value (i.e., the user-space synchronization scheme) to decide whether to continue to block or not.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The value pointed to by <i>uaddr</i> was not equal to the expected value <i>val</i> at the time of the call.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>timeout</i> did not point to a valid user-space address.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a signal (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)). Before Linux 2.6.22, this error could also be returned for a spurious wakeup; since Linux 2.6.22, this no longer happens.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The supplied <i>timeout</i> argument was invalid (<i>tv_sec</i> was less than zero, or <i>tv_nsec</i> was not less than 1,000,000,000).</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The timeout expired before the operation completed.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.0.</p> <h2>CAVEATS</h2>
<p><i>timeout</i> is interpreted as a <i>relative</i> value. This differs from other futex operations, where <i>timeout</i> is interpreted as an absolute value. To obtain the equivalent of <b>FUTEX_WAIT</b> with an absolute timeout, employ <b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const) with <i>val3</i> specified as <b>FUTEX_BITSET_MATCH_ANY</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
