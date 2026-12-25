---
title: "FUTEX_WAKE_BITSET(2)"
name: "futex_wake_bitset"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_wake_bitset/"
description: "FUTEX_WAIT_BITSET, FUTEX_WAKE_BITSET – selective futex waiting and waking"
---

<p>FUTEX_WAIT_BITSET, FUTEX_WAKE_BITSET – selective futex waiting and waking</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAIT_BITSET, uint32_t val,
             const struct timespec *timeout, NULL,
             uint32_t val3);
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAKE_BITSET, uint32_t val,
             NULL, NULL,
             uint32_t val3);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>FUTEX_WAIT_BITSET</b></dt> 
<dd>This operation is like <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) except that <i>val3</i> is used to provide a 32-bit bit mask to the kernel. This bit mask, in which at least one bit must be set, is stored in the kernel-internal state of the waiter. See the description of <b>FUTEX_WAKE_BITSET</b> for further details.</dd>
<dd>If <i>timeout</i> is not NULL, the structure it points to specifies an absolute timeout for the wait operation. If <i>timeout</i> is NULL, the operation can block indefinitely.</dd></dl>
<dl> 
<dt><b>FUTEX_WAKE_BITSET</b></dt> 
<dd>This operation is the same as <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) except that the <i>val3</i> argument is used to provide a 32-bit bit mask to the kernel. This bit mask, in which at least one bit must be set, is used to select which waiters should be woken up. The selection is done by a bitwise AND of the &quot;wake&quot; bit mask (i.e., the value in <i>val3</i>) and the bit mask which is stored in the kernel-internal state of the waiter (the &quot;wait&quot; bit mask that is set using <b>FUTEX_WAIT_BITSET</b>). All of the waiters for which the result of the AND is nonzero are woken up; the remaining waiters are left sleeping.</dd>
<dd>The effect of <b>FUTEX_WAIT_BITSET</b> and <b>FUTEX_WAKE_BITSET</b> is to allow selective wake-ups among multiple waiters that are blocked on the same futex. However, note that, depending on the use case, employing this bit-mask multiplexing feature on a futex can be less efficient than simply using multiple futexes, because employing bit-mask multiplexing requires the kernel to check all waiters on a futex, including those that are not interested in being woken up (i.e., they do not have the relevant bit set in their &quot;wait&quot; bit mask).</dd> 
 
<dd>The constant <b>FUTEX_BITSET_MATCH_ANY</b>, which corresponds to all 32 bits set in the bit mask, can be used as the <i>val3</i> argument for <b>FUTEX_WAIT_BITSET</b> and <b>FUTEX_WAKE_BITSET</b>. Other than differences in the handling of the <i>timeout</i> argument, the <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) operation is equivalent to <b>FUTEX_WAIT_BITSET</b> with <i>val3</i> specified as <b>FUTEX_BITSET_MATCH_ANY</b>; that is, allow a wake-up by any waker. The <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) operation is equivalent to <b>FUTEX_WAKE_BITSET</b> with <i>val3</i> specified as <b>FUTEX_BITSET_MATCH_ANY</b>; that is, wake up any waiter(s).</dd></dl> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The return value on success depends on the operation, as described in the following list:</p>
<dl> 
<dt><b>FUTEX_WAIT_BITSET</b></dt> 
<dd>Returns 0 if the caller was woken up. See <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) for how to interpret this correctly in practice.</dd> 
<dt><b>FUTEX_WAKE_BITSET</b></dt> 
<dd>Returns the number of waiters that were woken up.</dd>
</dl> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2).</p>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>(<b>FUTEX_WAIT_BITSET</b>) The value pointed to by <i>uaddr</i> was not equal to the expected value <i>val</i> at the time of the call.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>timeout</i> did not point to a valid user-space address.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A <b>FUTEX_WAIT_BITSET</b> operation was interrupted by a signal (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)). Before Linux 2.6.22, this error could also be returned for a spurious wakeup; since Linux 2.6.22, this no longer happens.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The supplied <i>timeout</i> argument was invalid (<i>tv_sec</i> was less than zero, or <i>tv_nsec</i> was not less than 1,000,000,000).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr2</i> does not point to a valid object—that is, the address is not four-byte-aligned.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The bit mask supplied in <i>val3</i> is zero.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>FUTEX_WAKE_BITSET</b>) The kernel detected an inconsistency between the user-space state at <i>uaddr</i> and the kernel state—that is, it detected a waiter which waits in <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) on <i>uaddr</i>.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The timeout expired before the operation completed.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.25.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2)</p>
