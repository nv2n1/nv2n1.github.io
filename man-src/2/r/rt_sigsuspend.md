---

title: "rt_sigsuspend(2)"
name: "rt_sigsuspend"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rt_sigsuspend/"
description: "sigsuspend, rt_sigsuspend – wait for a signal"
---

<p>sigsuspend, rt_sigsuspend – wait for a signal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigsuspend(const sigset_t *mask);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigsuspend():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>sigsuspend</b>() temporarily replaces the signal mask of the calling thread with the mask given by <i>mask</i> and then suspends the thread until delivery of a signal whose action is to invoke a signal handler or to terminate a process.</p>
<p>If the signal terminates the process, then <b>sigsuspend</b>() does not return. If the signal is caught, then <b>sigsuspend</b>() returns after the signal handler returns, and the signal mask is restored to the state before the call to <b>sigsuspend</b>().</p>
<p>It is not possible to block <b>SIGKILL</b> or <b>SIGSTOP</b>; specifying these signals in <i>mask</i>, has no effect on the thread's signal mask.</p> <h2>RETURN VALUE</h2>
<p><b>sigsuspend</b>() always returns -1, with <i>errno</i> set to indicate the error (normally, <b>EINTR</b>).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>mask</i> points to memory which is not a valid part of the process address space.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal; <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h3>C library/kernel differences</h3>
<p>The original Linux system call was named <b>sigsuspend</b>(). However, with the addition of real-time signals in Linux 2.2, the fixed-size, 32-bit <i>sigset_t</i> type supported by that system call was no longer fit for purpose. Consequently, a new system call, <b>rt_sigsuspend</b>(), was added to support an enlarged <i>sigset_t</i> type. The new system call takes a second argument, <i>size_t sigsetsize</i>, which specifies the size in bytes of the signal set in <i>mask</i>. This argument is currently required to have the value <i>sizeof(sigset_t)</i> (or the error <b>EINVAL</b> results). The glibc <b>sigsuspend</b>() wrapper function hides these details from us, transparently calling <b>rt_sigsuspend</b>() when the kernel provides it.</p> <h2>NOTES</h2>
<p>Normally, <b>sigsuspend</b>() is used in conjunction with <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) in order to prevent delivery of a signal during the execution of a critical code section. The caller first blocks the signals with <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2). When the critical code has completed, the caller then waits for the signals by calling <b>sigsuspend</b>() with the signal mask that was returned by <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) (in the <i>oldset</i> argument).</p>
<p>See <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3) for details on manipulating signal sets.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
