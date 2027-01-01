---
title: "thr_kill2(2)"
name: "thr_kill2"
section: "2"
letter: "t"
url: "/docs/linux/man/2-thr_kill2/"
description: "thr_kill – send signal to thread"
---

<p><code>thr_kill</code> – send signal to thread</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/thr.h&gt;
int
thr_kill(long id, int sig);
int
thr_kill2(pid_t pid, long id, int sig);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>thr_kill</code>() and <code>thr_kill2</code>() system calls allow sending a signal, specified by the <var>sig</var> argument, to some threads in a process. For the <code>thr_kill</code>() function, signalled threads are always limited to the current process. For the <code>thr_kill2</code>() function, the <var>pid</var> argument specifies the process with threads to be signalled.</p>
<p>The <var>id</var> argument specifies which threads get the signal. If <var>id</var> is equal to -1, all threads in the specified process are signalled. Otherwise, only the thread with the thread identifier equal to the argument is signalled.</p>
<p>The <var>sig</var> argument defines the delivered signal. It must be a valid signal number or zero. In the latter case no signal is actually sent, and the call is used to verify the liveness of the thread.</p>
<p>The signal is delivered with <code>siginfo</code> <code>si_code</code> set to <code>SI_LWP</code>.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>thr_kill</code>() and <code>thr_kill2</code>() will return zero, otherwise -1 is returned, and <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>thr_kill</code>() and <code>thr_kill2</code>() operations return the following errors:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>sig</var> argument is not zero and does not specify valid signal.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The specified process or thread was not found.</dd>
</dl>
<p>Additionally, the <code>thr_kill2</code>() may return the following errors:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The current process does not have sufficient privilege to check existence or send a signal to the specified process.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-kill/">kill</a>(2), thr_exit(2), thr_new(2), thr_self(2), thr_set_name(2), _umtx_op(2), <a href="/docs/linux/man/3-pthread_kill/">pthread_kill</a>(3), <a href="/docs/linux/man/3-signal/">signal</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>thr_kill</code>() and <code>thr_kill2</code>() system calls are non-standard and are used by the 1:1 Threading Library (libthr, -lthr) to implement IEEE Std 1003.1-2001 (“POSIX.1”) pthread(3) functionality.</p>
