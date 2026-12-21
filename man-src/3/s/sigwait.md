---
title: "sigwait(3)"
name: "sigwait"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigwait/"
description: "sigwait – wait for a signal"
---

<p>sigwait – wait for a signal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigwait(const sigset_t *restrict set, int *restrict sig);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigwait():</p><pre><code>    Since glibc 2.26:
        _POSIX_C_SOURCE &gt;= 199506L
    glibc 2.25 and earlier:
        _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sigwait</b>() function suspends execution of the calling thread until one of the signals specified in the signal set <i>set</i> becomes pending. For a signal to become pending, it must first be blocked with <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2). The function accepts the signal (removes it from the pending list of signals), and returns the signal number in <i>sig</i>.</p>
<p>The operation of <b>sigwait</b>() is the same as <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), except that:</p>
<dl> 
<dt>•</dt> 
<dd><b>sigwait</b>() returns only the signal number, rather than a <i>siginfo_t</i> structure describing the signal.</dd> 
<dt>•</dt> 
<dd>The return values of the two functions are different.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>sigwait</b>() returns 0. On error, it returns a positive error number (listed in ERRORS).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>set</i> contains an invalid signal number.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sigwait ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p><b>sigwait</b>() is implemented using <b><a href="/docs/linux/man/2-sigtimedwait/">sigtimedwait</a></b>(2); consult its <b>NOTES</b>.</p>
<p>The glibc implementation of <b>sigwait</b>() silently ignores attempts to wait for the two real-time signals that are used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2), <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
