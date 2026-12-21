---
title: "sigqueue(3)"
name: "sigqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigqueue/"
description: "sigqueue – queue a signal and data to a process"
---

<p>sigqueue – queue a signal and data to a process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigqueue(pid_t pid, int sig, const union sigval value);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigqueue():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L</code></pre><h2>DESCRIPTION</h2>
<p><b>sigqueue</b>() sends the signal specified in <i>sig</i> to the process whose PID is given in <i>pid</i>. The permissions required to send a signal are the same as for <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2). As with <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), the null signal (0) can be used to check if a process with a given PID exists.</p>
<p>The <i>value</i> argument is used to specify an accompanying item of data (either an integer or a pointer value) to be sent with the signal, and has the following type:</p>

<pre>union sigval {
    int   sival_int;
    void *sival_ptr;
};
</pre><p>If the receiving process has installed a handler for this signal using the <b>SA_SIGINFO</b> flag to <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), then it can obtain this data via the <i>si_value</i> field of the <i>siginfo_t</i> structure passed as the second argument to the handler. Furthermore, the <i>si_code</i> field of that structure will be set to <b>SI_QUEUE</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sigqueue</b>() returns 0, indicating that the signal was successfully queued to the receiving process. Otherwise, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The limit of signals which may be queued has been reached. (See <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) for further information.)</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>sig</i> was invalid.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The process does not have permission to send the signal to the receiving process. For the required permissions, see <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No process has a PID matching <i>pid</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sigqueue ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>On Linux, <b>sigqueue</b>() is implemented using the <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2) system call. The system call differs in its third argument, which is the <i>siginfo_t</i> structure that will be supplied to the receiving process's signal handler or returned by the receiving process's <b><a href="/docs/linux/man/2-sigtimedwait/">sigtimedwait</a></b>(2) call. Inside the glibc <b>sigqueue</b>() wrapper, this argument, <i>uinfo</i>, is initialized as follows:</p>

<pre>uinfo.si_signo = sig;      /* Argument supplied to sigqueue() */
uinfo.si_code = SI_QUEUE;
uinfo.si_pid = getpid();   /* Process ID of sender */
uinfo.si_uid = getuid();   /* Real UID of sender */
uinfo.si_value = val;      /* Argument supplied to sigqueue() */
</pre><h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>Linux 2.2. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>If this function results in the sending of a signal to the process that invoked it, and that signal was not blocked by the calling thread, and no other threads were willing to handle this signal (either by having it unblocked, or by waiting for it using <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3)), then at least some signal must be delivered to this thread before this function returns.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/3-pthread_sigqueue/">pthread_sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
