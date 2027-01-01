---
title: "sigwait(2)"
name: "sigwait"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sigwait/"
description: "sigwait – select a set of signals"
---

<p><code>sigwait</code> – select a set of signals</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int
sigwait(const sigset_t * restrict set, int * restrict sig);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sigwait</code>() system call selects a set of signals, specified by <var>set</var>. If none of the selected signals are pending, <code>sigwait</code>() waits until one or more of the selected signals has been generated. Then <code>sigwait</code>() atomically clears one of the selected signals from the set of pending signals (for the process or for the current thread) and sets the location pointed to by <var>sig</var> to the signal number that was cleared.</p>
<p>The signals specified by <var>set</var> should be blocked at the time of the call to <code>sigwait</code>().</p>
<p>If more than one thread is using <code>sigwait</code>() to wait for the same signal, no more than one of these threads will return from <code>sigwait</code>() with the signal number. If more than a single thread is blocked in <code>sigwait</code>() for a signal when that signal is generated for the process, it is unspecified which of the waiting threads returns from <code>sigwait</code>(). If the signal is generated for a specific thread, as by <code>pthread_kill</code>(), only that thread will return.</p>
<p>Should any of the multiple pending signals in the range <code>SIGRTMIN</code> to <code>SIGRTMAX</code> be selected, it will be the lowest numbered one. The selection order between realtime and non-realtime signals, or between multiple pending non-realtime signals, is unspecified.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The <code>sigwait</code>() function is implemented as a wrapper around the <code>__sys_sigwait</code>() system call, which retries the call on <code>EINTR</code> error.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>sigwait</code>() returns 0 and sets the location pointed to by <var>sig</var> to the cleared signal number. Otherwise, an error number is returned.</p> <h2>ERRORS</h2>
<p>The <code>sigwait</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>set</var> argument specifies one or more invalid signal numbers.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/2-sigpending/">sigpending</a>(2), <a href="/docs/linux/man/2-sigqueue/">sigqueue</a>(2), <a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a>(2), <a href="/docs/linux/man/2-sigtimedwait/">sigtimedwait</a>(2), <a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a>(2), <a href="/docs/linux/man/3-pause/">pause</a>(3), <a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>sigwait</code>() function conforms to ISO/IEC 9945-1:1996 (“POSIX.1”).</p>
