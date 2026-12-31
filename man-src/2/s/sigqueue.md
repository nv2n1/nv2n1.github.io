---

title: "sigqueue(2)"
name: "sigqueue"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sigqueue/"
description: "sigqueue – queue a signal to a process (REALTIME)"
---

<p><code>sigqueue</code> – queue a signal to a process (REALTIME)</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int
sigqueue(pid_t pid, int signo, const union sigval value);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sigqueue</code>() system call causes the signal specified by <var>signo</var> to be sent with the value specified by <var>value</var> to the process specified by <var>pid</var>. If <var>signo</var> is zero (the null signal), error checking is performed but no signal is actually sent. The null signal can be used to check the validity of PID.</p>
<p>The conditions required for a process to have permission to queue a signal to another process are the same as for the <a href="/docs/linux/man/2-kill/">kill</a>(2) system call. The <code>sigqueue</code>() system call queues a signal to a single process specified by the <var>pid</var> argument.</p>
<p>The <code>sigqueue</code>() system call returns immediately. If the resources were available to queue the signal, the signal will be queued and sent to the receiving process.</p>
<p>If the value of <var>pid</var> causes <var>signo</var> to be generated for the sending process, and if <var>signo</var> is not blocked for the calling thread and if no other thread has <var>signo</var> unblocked or is waiting in a <code>sigwait</code>() system call for <var>signo</var>, either <var>signo</var> or at least the pending, unblocked signal will be delivered to the calling thread before <code>sigqueue</code>() returns. Should any multiple pending signals in the range <code>SIGRTMIN</code> to <code>SIGRTMAX</code> be selected for delivery, it is the lowest numbered one. The selection order between realtime and non-realtime signals, or between multiple pending non-realtime signals, is unspecified.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>sigqueue</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>No resources are available to queue the signal. The process has already queued {<code>SIGQUEUE_MAX</code>} signals that are still pending at the receiver(s), or a system-wide resource limit has been exceeded.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>signo</var> argument is an invalid or unsupported signal number.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have the appropriate privilege to send the signal to the receiving process.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The process <var>pid</var> does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-kill/">kill</a>(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/2-sigpending/">sigpending</a>(2), <a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a>(2), <a href="/docs/linux/man/2-sigtimedwait/">sigtimedwait</a>(2), sigwait(2), <a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a>(2), <a href="/docs/linux/man/3-pause/">pause</a>(3), <a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a>(3), siginfo(3)</p> <h2>STANDARDS</h2>
<p>The <code>sigqueue</code>() system call conforms to IEEE Std 1003.1-2004 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>Support for POSIX realtime signal queue first appeared in FreeBSD 7.0.</p> <h2>CAVEATS</h2>
<p>When using <code>sigqueue</code> to send signals to a process which might have a different ABI (for instance, one is 32-bit and the other 64-bit), the <var>sival_int</var> member of <var>value</var> can be delivered reliably, but the <var>sival_ptr</var> may be truncated in endian dependent ways and must not be relied on. Further, many pointer integrity schemes disallow sending pointers to other processes, and this technique should not be used in programs intended to be portable.</p>
