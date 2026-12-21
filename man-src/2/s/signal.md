---

title: "signal(2)"
name: "signal"
section: "2"
letter: "s"
url: "/docs/linux/man/2-signal/"
description: "signal – ANSI C signal handling"
---

<p>signal – ANSI C signal handling</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
typedef typeof(void (int))  *sighandler_t;
sighandler_t signal(int signum, sighandler_t handler);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: the behavior of <b>signal</b>() varies across UNIX versions, and has also varied historically across different versions of Linux. <b>Avoid its use</b>: use <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) instead. See <i>Portability</i> below.</p>
<p><b>signal</b>() sets the disposition of the signal <i>signum</i> to <i>handler</i>, which is either <b>SIG_IGN</b>, <b>SIG_DFL</b>, or the address of a programmer-defined function (a &quot;signal handler&quot;).</p>
<p>If the signal <i>signum</i> is delivered to the process, then one of the following happens:</p>
<dl> 
<dt>*</dt> 
<dd>If the disposition is set to <b>SIG_IGN</b>, then the signal is ignored.</dd> 
<dt>*</dt> 
<dd>If the disposition is set to <b>SIG_DFL</b>, then the default action associated with the signal (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)) occurs.</dd> 
<dt>*</dt> 
<dd>If the disposition is set to a function, then first either the disposition is reset to <b>SIG_DFL</b>, or the signal is blocked (see <i>Portability</i> below), and then <i>handler</i> is called with argument <i>signum</i>. If invocation of the handler caused the signal to be blocked, then the signal is unblocked upon return from the handler.</dd>
</dl>
<p>The signals <b>SIGKILL</b> and <b>SIGSTOP</b> cannot be caught or ignored.</p> <h2>RETURN VALUE</h2>
<p><b>signal</b>() returns the previous value of the signal handler. On failure, it returns <b>SIG_ERR</b>, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>signum</i> is invalid.</dd>
</dl> <h2>VERSIONS</h2>
<p>The use of <i>sighandler_t</i> is a GNU extension, exposed if <b>_GNU_SOURCE</b> is defined; glibc also defines (the BSD-derived) <i>sig_t</i> if <b>_BSD_SOURCE</b> (glibc 2.19 and earlier) or <b>_DEFAULT_SOURCE</b> (glibc 2.19 and later) is defined. The standard definition of <b>signal</b>() is:</p>

<pre><b>typeof(void (int)) *signal(int </b><i>signum</i><b>, typeof(void (int)) *</b><i>handler</i><b>);</b>
</pre><h3>Portability</h3>
<p>The only portable use of <b>signal</b>() is to set a signal's disposition to <b>SIG_DFL</b> or <b>SIG_IGN</b>. The semantics when using <b>signal</b>() to establish a signal handler vary across systems (and POSIX.1 explicitly permits this variation); <b>do not use it for this purpose.</b></p>
<p>POSIX.1 solved the portability mess by specifying <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), which provides explicit control of the semantics when a signal handler is invoked; use that interface instead of <b>signal</b>().</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001.</p>
<p>In the original UNIX systems, when a handler that was established using <b>signal</b>() was invoked by the delivery of a signal, the disposition of the signal would be reset to <b>SIG_DFL</b>, and the system did not block delivery of further instances of the signal. This is equivalent to calling <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) with the following flags:</p>

<pre>sa.sa_flags = SA_RESETHAND | SA_NODEFER;
</pre><p>System V also provides these semantics for <b>signal</b>(). This was bad because the signal might be delivered again before the handler had a chance to reestablish itself. Furthermore, rapid deliveries of the same signal could result in recursive invocations of the handler.</p>
<p>BSD improved on this situation, but unfortunately also changed the semantics of the existing <b>signal</b>() interface while doing so. On BSD, when a signal handler is invoked, the signal disposition is not reset, and further instances of the signal are blocked from being delivered while the handler is executing. Furthermore, certain blocking system calls are automatically restarted if interrupted by a signal handler (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)). The BSD semantics are equivalent to calling <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) with the following flags:</p>

<pre>sa.sa_flags = SA_RESTART;
</pre><p>The situation on Linux is as follows:</p>
<dl> 
<dt>•</dt> 
<dd>The kernel's <b>signal</b>() system call provides System V semantics.</dd> 
<dt>•</dt> 
<dd>By default, in glibc 2 and later, the <b>signal</b>() wrapper function does not invoke the kernel system call. Instead, it calls <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) using flags that supply BSD semantics. This default behavior is provided as long as a suitable feature test macro is defined: <b>_BSD_SOURCE</b> on glibc 2.19 and earlier or <b>_DEFAULT_SOURCE</b> in glibc 2.19 and later. (By default, these macros are defined; see <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7) for details.) If such a feature test macro is not defined, then <b>signal</b>() provides System V semantics.</dd>
</dl> <h2>NOTES</h2>
<p>The effects of <b>signal</b>() in a multithreaded process are unspecified.</p>
<p>According to POSIX, the behavior of a process is undefined after it ignores a <b>SIGFPE</b>, <b>SIGILL</b>, or <b>SIGSEGV</b> signal that was not generated by <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) or <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3). Integer division by zero has undefined result. On some architectures it will generate a <b>SIGFPE</b> signal. (Also dividing the most negative integer by -1 may generate <b>SIGFPE</b>.) Ignoring this signal might lead to an endless loop.</p>
<p>See <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) for details on what happens when the disposition <b>SIGCHLD</b> is set to <b>SIG_IGN</b>.</p>
<p>See <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7) for a list of the async-signal-safe functions that can be safely called from inside a signal handler.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2), <b><a href="/docs/linux/man/3-bsd_signal/">bsd_signal</a></b>(3), <b><a href="/docs/linux/man/3-killpg/">killpg</a></b>(3), <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3), <b><a href="/docs/linux/man/3-siginterrupt/">siginterrupt</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/3-sigvec/">sigvec</a></b>(3), <b><a href="/docs/linux/man/3-sysv_signal/">sysv_signal</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
