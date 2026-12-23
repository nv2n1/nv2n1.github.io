---
title: "sigsuspend(3)"
name: "sigsuspend"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigsuspend/"
description: "sigsuspend – wait for a signal"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sigsuspend – wait for a signal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigsuspend(const sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sigsuspend</i>() function shall replace the current signal mask of the calling thread with the set of signals pointed to by <i>sigmask</i> and then suspend the thread until delivery of a signal whose action is either to execute a signal-catching function or to terminate the process. This shall not cause any other signals that may have been pending on the process to become pending on the thread.</p>
<p>If the action is to terminate the process then <i>sigsuspend</i>() shall never return. If the action is to execute a signal-catching function, then <i>sigsuspend</i>() shall return after the signal-catching function returns, with the signal mask restored to the set that existed prior to the <i>sigsuspend</i>() call.</p>
<p>It is not possible to block signals that cannot be ignored. This is enforced by the system without causing an error to be indicated.</p> <h2>RETURN VALUE</h2>
<p>Since <i>sigsuspend</i>() suspends thread execution indefinitely, there is no successful completion return value. If a return occurs, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>sigsuspend</i>() function shall fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>A signal is caught by the calling process and control is returned from the signal-catching function.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Normally, at the beginning of a critical code section, a specified set of signals is blocked using the <i>sigprocmask</i>() function. When the thread has completed the critical section and needs to wait for the previously blocked signal(s), it pauses by calling <i>sigsuspend</i>() with the mask that was returned by the <i>sigprocmask</i>() call.</p> <h2>RATIONALE</h2>
<p>Code which wants to avoid the ambiguity of the signal mask for thread cancellation handlers can install an additional cancellation handler which resets the signal mask to the expected value.</p>
 <pre>void cleanup(void *arg)
{
    sigset_t *ss = (sigset_t *) arg;
    pthread_sigmask(SIG_SETMASK, ss, NULL);
}</pre>
<pre>int call_sigsuspend(const sigset_t *mask)
{
    sigset_t oldmask;
    int result;
    pthread_sigmask(SIG_SETMASK, NULL, &amp;oldmask);
    pthread_cleanup_push(cleanup, &amp;oldmask);
    result = sigsuspend(sigmask);
    pthread_cleanup_pop(0);
    return result;
}</pre> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.4</i>, <i>Signal Concepts</i>, <i><i>pause</i>()</i>, <i><i>sigaction</i>()</i>, <i><i>sigaddset</i>()</i>, <i><i>sigdelset</i>()</i>, <i><i>sigemptyset</i>()</i>, <i><i>sigfillset</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;signal.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
