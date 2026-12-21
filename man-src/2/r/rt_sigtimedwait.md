---

title: "rt_sigtimedwait(2)"
name: "rt_sigtimedwait"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rt_sigtimedwait/"
description: "sigwaitinfo, sigtimedwait, rt_sigtimedwait – synchronously wait for queued signals"
---

<p>sigwaitinfo, sigtimedwait, rt_sigtimedwait – synchronously wait for queued signals</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigwaitinfo(const sigset_t *restrict set,
                siginfo_t *_Nullable restrict info);
int sigtimedwait(const sigset_t *restrict set,
                siginfo_t *_Nullable restrict info,
                const struct timespec *restrict timeout);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigwaitinfo(), sigtimedwait():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L</code></pre><h2>DESCRIPTION</h2>
<p><b>sigwaitinfo</b>() suspends execution of the calling thread until one of the signals in <i>set</i> is pending (If one of the signals in <i>set</i> is already pending for the calling thread, <b>sigwaitinfo</b>() will return immediately.)</p>
<p><b>sigwaitinfo</b>() removes the signal from the set of pending signals and returns the signal number as its function result. If the <i>info</i> argument is not NULL, then the buffer that it points to is used to return a structure of type <i>siginfo_t</i> (see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)) containing information about the signal.</p>
<p>If multiple signals in <i>set</i> are pending for the caller, the signal that is retrieved by <b>sigwaitinfo</b>() is determined according to the usual ordering rules; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) for further details.</p>
<p><b>sigtimedwait</b>() operates in exactly the same way as <b>sigwaitinfo</b>() except that it has an additional argument, <i>timeout</i>, which specifies the interval for which the thread is suspended waiting for a signal. (This interval will be rounded up to the system clock granularity, and kernel scheduling delays mean that the interval may overrun by a small amount.) This argument is a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure.</p>
<p>If both fields of this structure are specified as 0, a poll is performed: <b>sigtimedwait</b>() returns immediately, either with information about a signal that was pending for the caller, or with an error if none of the signals in <i>set</i> was pending.</p> <h2>RETURN VALUE</h2>
<p>On success, both <b>sigwaitinfo</b>() and <b>sigtimedwait</b>() return a signal number (i.e., a value greater than zero). On failure both calls return -1, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>No signal in <i>set</i> became pending within the <i>timeout</i> period specified to <b>sigtimedwait</b>().</dd> 
<dt><b>EINTR</b></dt> 
<dd>The wait was interrupted by a signal handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7). (This handler was for a signal other than one of those in <i>set</i>.)</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>timeout</i> was invalid.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>On Linux, <b>sigwaitinfo</b>() is a library function implemented on top of <b>sigtimedwait</b>().</p>
<p>The glibc wrapper functions for <b>sigwaitinfo</b>() and <b>sigtimedwait</b>() silently ignore attempts to wait for the two real-time signals that are used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p>
<p>The original Linux system call was named <b>sigtimedwait</b>(). However, with the addition of real-time signals in Linux 2.2, the fixed-size, 32-bit <i>sigset_t</i> type supported by that system call was no longer fit for purpose. Consequently, a new system call, <b>rt_sigtimedwait</b>(), was added to support an enlarged <i>sigset_t</i> type. The new system call takes a fourth argument, <i>size_t sigsetsize</i>, which specifies the size in bytes of the signal set in <i>set</i>. This argument is currently required to have the value <i>sizeof(sigset_t)</i> (or the error <b>EINVAL</b> results). The glibc <b>sigtimedwait</b>() wrapper function hides these details from us, transparently calling <b>rt_sigtimedwait</b>() when the kernel provides it.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>In normal usage, the calling program blocks the signals in <i>set</i> via a prior call to <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) (so that the default disposition for these signals does not occur if they become pending between successive calls to <b>sigwaitinfo</b>() or <b>sigtimedwait</b>()) and does not establish handlers for these signals. In a multithreaded program, the signal should be blocked in all threads, in order to prevent the signal being treated according to its default disposition in a thread other than the one calling <b>sigwaitinfo</b>() or <b>sigtimedwait</b>()).</p>
<p>The set of signals that is pending for a given thread is the union of the set of signals that is pending specifically for that thread and the set of signals that is pending for the process as a whole (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</p>
<p>Attempts to wait for <b>SIGKILL</b> and <b>SIGSTOP</b> are silently ignored.</p>
<p>If multiple threads of a process are blocked waiting for the same signal(s) in <b>sigwaitinfo</b>() or <b>sigtimedwait</b>(), then exactly one of the threads will actually receive the signal if it becomes pending for the process as a whole; which of the threads receives the signal is indeterminate.</p>
<p><b>sigwaitinfo</b>() or <b>sigtimedwait</b>(), can't be used to receive signals that are synchronously generated, such as the <b>SIGSEGV</b> signal that results from accessing an invalid memory address or the <b>SIGFPE</b> signal that results from an arithmetic error. Such signals can be caught only via signal handler.</p>
<p>POSIX leaves the meaning of a NULL value for the <i>timeout</i> argument of <b>sigtimedwait</b>() unspecified, permitting the possibility that this has the same meaning as a call to <b>sigwaitinfo</b>(), and indeed this is what is done on Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
