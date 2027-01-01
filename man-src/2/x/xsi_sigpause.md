---
title: "xsi_sigpause(2)"
name: "xsi_sigpause"
section: "2"
letter: "x"
url: "/docs/linux/man/2-xsi_sigpause/"
description: "sighold, sigignore, sigpause, sigrelse, sigset – legacy interface for signal management"
---

<p><code>sighold</code>, <code>sigignore</code>, <code>sigpause</code>, <code>sigrelse</code>, <code>sigset</code> – legacy interface for signal management</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int
sighold(int sig);
int
sigignore(int sig);
int
xsi_sigpause(int sigmask);
int
sigrelse(int sig);
void (*)(int)
sigset(int, void (*disp)(int));
int
sigpause(int sigmask);</code></pre><h2>DESCRIPTION</h2>
<p><b>This interface is made obsolete by</b> <a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a>(2) <b>and</b> <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2).</p>
<p>The <code>sigset</code>() function modifies signal dispositions. The <var>sig</var> argument specifies the signal, which may be any signal except <code>SIGKILL</code> and <code>SIGSTOP</code>. The <var>disp</var> argument specifies the signal's disposition, which may be <code>SIG_DFL</code>, <code>SIG_IGN</code>, or the address of a signal handler. If <code>sigset</code>() is used, and <var>disp</var> is the address of a signal handler, the system adds <var>sig</var> to the signal mask of the calling process before executing the signal handler; when the signal handler returns, the system restores the signal mask of the calling process to its state prior to the delivery of the signal. In addition, if <code>sigset</code>() is used, and <var>disp</var> is equal to <code>SIG_HOLD</code>, <var>sig</var> is added to the signal mask of the calling process and <var>sig 's</var> disposition remains unchanged. If <code>sigset</code>() is used, and <var>disp</var> is not equal to <code>SIG_HOLD</code>, <var>sig</var> is removed from the signal mask of the calling process.</p>
<p>The <code>sighold</code>() function adds <var>sig</var> to the signal mask of the calling process.</p>
<p>The <code>sigrelse</code>() function removes <var>sig</var> from the signal mask of the calling process.</p>
<p>The <code>sigignore</code>() function sets the disposition of <var>sig</var> to <code>SIG_IGN</code>.</p>
<p>The <code>xsi_sigpause</code>() function removes <var>sig</var> from the signal mask of the calling process and suspend the calling process until a signal is received. The <code>xsi_sigpause</code>() function restores the signal mask of the process to its original state before returning.</p>
<p>The <code>sigpause</code>() function assigns <var>sigmask</var> to the set of masked signals and then waits for a signal to arrive; on return the set of masked signals is restored. The <var>sigmask</var> argument is usually 0 to indicate that no signals are to be blocked.</p> <h2>RETURN VALUES</h2>
<p>The <code>sigpause</code>() and <code>xsi_sigpause</code>() functions always terminate by being interrupted, returning -1 with <var>errno</var> set to <code>EINTR</code>.</p>
<p>Upon successful completion, <code>sigset</code>() returns <code>SIG_HOLD</code> if the signal had been blocked and the signal's previous disposition if it had not been blocked. Otherwise, <code>SIG_ERR</code> is returned and <var>errno</var> set to indicate the error.</p>
<p>For all other functions, upon successful completion, 0 is returned. Otherwise, -1 is returned and <var>errno</var> is set to indicate the error:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>sig</var> argument is not a valid signal number.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>For <code>sigset</code>() and <code>sigignore</code>() functions, an attempt was made to catch or ignore <code>SIGKILL</code> or <code>SIGSTOP</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-kill/">kill</a>(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), sigblock(2), <a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a>(2), <a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a>(2), sigvec(2)</p> <h2>STANDARDS</h2>
<p>The <code>sigpause</code>() function is implemented for compatibility with historic 4.3BSD applications. An incompatible interface by the same name, which used a single signal number rather than a mask, was present in AT&amp;T System V UNIX, and was copied from there into the <b>X/Open System Interfaces</b> (XSI) option of IEEE Std 1003.1-2001 (“POSIX.1”). FreeBSD implements it under the name <code>xsi_sigpause</code>(). The <code>sighold</code>(), <code>sigignore</code>(), <code>sigrelse</code>() and <code>sigset</code>() functions are implemented for compatibility with <b>System V</b> and <b>XSI</b> interfaces.</p> <h2>HISTORY</h2>
<p>The <code>sigpause</code>() function appeared in 4.2BSD and has been deprecated. All other functions appeared in FreeBSD 8.1 and were deprecated before being implemented.</p>
