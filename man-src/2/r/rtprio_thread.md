---
title: "rtprio_thread(2)"
name: "rtprio_thread"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rtprio_thread/"
description: "rtprio, rtprio_thread – examine or modify realtime or idle priority"
---

<p><code>rtprio</code>, <code>rtprio_thread</code> – examine or modify realtime or idle priority</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/rtprio.h&gt;
int
rtprio(int function, pid_t pid, struct rtprio *rtp);
int
rtprio_thread(int function, lwpid_t lwpid, struct rtprio *rtp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rtprio</code>() system call is used to lookup or change the realtime or idle priority of a process, or the calling thread. The <code>rtprio_thread</code>() system call is used to lookup or change the realtime or idle priority of a thread.</p>
<p>The <var>function</var> argument specifies the operation to be performed. RTP_LOOKUP to lookup the current priority, and RTP_SET to set the priority.</p>
<p>For the <code>rtprio</code>() system call, the <var>pid</var> argument specifies the process to operate on, 0 for the calling thread. When <var>pid</var> is non-zero, the system call reports the highest priority in the process, or sets all threads' priority in the process, depending on value of the <var>function</var> argument.</p>
<p>For the <code>rtprio_thread</code>() system call, the <var>lwpid</var> specifies the thread to operate on, 0 for the calling thread.</p>
<p>The <var>*rtp</var> argument is a pointer to a struct rtprio which is used to specify the priority and priority type. This structure has the following form:</p> <pre>struct rtprio {
	u_short	type;
	u_short prio;
};</pre> <p>The value of the <var>type</var> field may be RTP_PRIO_REALTIME for realtime priorities, RTP_PRIO_NORMAL for normal priorities, and RTP_PRIO_IDLE for idle priorities. The priority specified by the <var>prio</var> field ranges between 0 and <code>RTP_PRIO_MAX</code> (usually 31). 0 is the highest possible priority.</p>
<p>Realtime and idle priority is inherited through fork() and exec().</p>
<p>A realtime thread can only be preempted by a thread of equal or higher priority, or by an interrupt; idle priority threads will run only when no other real/normal priority thread is runnable. Higher real/idle priority threads preempt lower real/idle priority threads. Threads of equal real/idle priority are run round-robin.</p> <h2>RETURN VALUES</h2>
<p>The <code>rtprio</code>() and <code>rtprio_thread</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>rtprio</code>() and <code>rtprio_thread</code>() system calls will fail if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The rtp pointer passed to <code>rtprio</code>() or <code>rtprio_thread</code>() was invalid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The specified <var>prio</var> was out of range.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The calling thread is not allowed to set the realtime priority. Only root is allowed to change the realtime priority of any thread, and non-root may only change the idle priority of threads the user owns, when the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>security.bsd.unprivileged_idprio</var> is set to non-zero.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The specified process or thread was not found or visible.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nice/">nice</a>(1), <a href="/docs/linux/man/1-ps/">ps</a>(1), rtprio(1), <a href="/docs/linux/man/2-setpriority/">setpriority</a>(2), <a href="/docs/linux/man/3-nice/">nice</a>(3), renice(8), p_cansee(9)</p> <h2>AUTHORS</h2>
<p>The original author was Henrik Vestergaard Draboel &lt;<a href="mailto:hvd@terry.ping.dk">hvd@terry.ping.dk</a>&gt;. This implementation in FreeBSD was substantially rewritten by David Greenman. The <code>rtprio_thread</code>() system call was implemented by David Xu.</p>
