---
title: "sigignore(3)"
name: "sigignore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigignore/"
description: "sigset, sighold, sigrelse, sigignore – System V signal API"
---

<p>sigset, sighold, sigrelse, sigignore – System V signal API</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
typedef typeof(void (int))  *sighandler_t;
[[deprecated]] sighandler_t sigset(int sig, sighandler_t disp);
[[deprecated]] int sighold(int sig);
[[deprecated]] int sigrelse(int sig);
[[deprecated]] int sigignore(int sig);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigset(), sighold(), sigrelse(), sigignore():</p><pre><code>    _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>These functions are provided in glibc as a compatibility interface for programs that make use of the historical System V signal API. This API is obsolete: new applications should use the POSIX signal API (<b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), etc.)</p>
<p>The <b>sigset</b>() function modifies the disposition of the signal <i>sig</i>. The <i>disp</i> argument can be the address of a signal handler function, or one of the following constants:</p>
<dl> 
<dt><b>SIG_DFL</b></dt> 
<dd>Reset the disposition of <i>sig</i> to the default.</dd> 
<dt><b>SIG_IGN</b></dt> 
<dd>Ignore <i>sig</i>.</dd> 
<dt><b>SIG_HOLD</b></dt> 
<dd>Add <i>sig</i> to the process's signal mask, but leave the disposition of <i>sig</i> unchanged.</dd>
</dl>
<p>If <i>disp</i> specifies the address of a signal handler, then <i>sig</i> is added to the process's signal mask during execution of the handler.</p>
<p>If <i>disp</i> was specified as a value other than <b>SIG_HOLD</b>, then <i>sig</i> is removed from the process's signal mask.</p>
<p>The dispositions for <b>SIGKILL</b> and <b>SIGSTOP</b> cannot be changed.</p>
<p>The <b>sighold</b>() function adds <i>sig</i> to the calling process's signal mask.</p>
<p>The <b>sigrelse</b>() function removes <i>sig</i> from the calling process's signal mask.</p>
<p>The <b>sigignore</b>() function sets the disposition of <i>sig</i> to <b>SIG_IGN</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sigset</b>() returns <b>SIG_HOLD</b> if <i>sig</i> was blocked before the call, or the signal's previous disposition if it was not blocked before the call. On error, <b>sigset</b>() returns -1, with <i>errno</i> set to indicate the error. (But see BUGS below.)</p>
<p>The <b>sighold</b>(), <b>sigrelse</b>(), and <b>sigignore</b>() functions return 0 on success; on error, these functions return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>For <b>sigset</b>() see the ERRORS under <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) and <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2).</p>
<p>For <b>sighold</b>() and <b>sigrelse</b>() see the ERRORS under <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2).</p>
<p>For <b>sigignore</b>(), see the errors under <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sigset (), sighold (), sigrelse (), sigignore ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p>
<dl> 
<dt><i>sighandler_t</i></dt> 
<dd>GNU. POSIX.1 uses the same type but without a <i>typedef</i>.</dd>
</dl> <h2>HISTORY</h2>
<p>glibc 2.1. SVr4, POSIX.1-2001. POSIX.1-2008 marks these functions as obsolete, recommending the use of <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3), and <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2) instead.</p> <h2>NOTES</h2>
<p>The <b>sigset</b>() function provides reliable signal handling semantics (as when calling <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) with <i>sa_mask</i> equal to 0).</p>
<p>On System V, the <b>signal</b>() function provides unreliable semantics (as when calling <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) with <i>sa_mask</i> equal to <i>SA_RESETHAND | SA_NODEFER</i>). On BSD, <b>signal</b>() provides reliable semantics. POSIX.1-2001 leaves these aspects of <b>signal</b>() unspecified. See <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) for further details.</p>
<p>In order to wait for a signal, BSD and System V both provided a function named <b><a href="/docs/linux/man/3-sigpause/">sigpause</a></b>(3), but this function has a different argument on the two systems. See <b><a href="/docs/linux/man/3-sigpause/">sigpause</a></b>(3) for details.</p> <h2>BUGS</h2>
<p>Before glibc 2.2, <b>sigset</b>() did not unblock <i>sig</i> if <i>disp</i> was specified as a value other than <b>SIG_HOLD</b>.</p>
<p>Before glibc 2.5, <b>sigset</b>() does not correctly return the previous disposition of the signal in two cases. First, if <i>disp</i> is specified as <b>SIG_HOLD</b>, then a successful <b>sigset</b>() always returns <b>SIG_HOLD</b>. Instead, it should return the previous disposition of the signal (unless the signal was blocked, in which case <b>SIG_HOLD</b> should be returned). Second, if the signal is currently blocked, then the return value of a successful <b>sigset</b>() should be <b>SIG_HOLD</b>. Instead, the previous disposition of the signal is returned. These problems have been fixed since glibc 2.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3), <b><a href="/docs/linux/man/3-sigpause/">sigpause</a></b>(3), <b><a href="/docs/linux/man/3-sigvec/">sigvec</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
