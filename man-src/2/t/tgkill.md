---

title: "tgkill(2)"
name: "tgkill"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tgkill/"
description: "tkill, tgkill – send a signal to a thread"
---

<p>tkill, tgkill – send a signal to a thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;           /* Definition of SIG* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[deprecated]] int syscall(SYS_tkill, pid_t tid, int sig);
#include &lt;signal.h&gt;
int tgkill(pid_t tgid, pid_t tid, int sig);</code></pre><p>Note: glibc provides no wrapper for tkill(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>tgkill</b>() sends the signal <i>sig</i> to the thread with the thread ID <i>tid</i> in the thread group <i>tgid</i>. (By contrast, <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) can be used to send a signal only to a process (i.e., thread group) as a whole, and the signal will be delivered to an arbitrary thread within that process.)</p>
<p><b>tkill</b>() is an obsolete predecessor to <b>tgkill</b>(). It allows only the target thread ID to be specified, which may result in the wrong thread being signaled if a thread terminates and its thread ID is recycled. Avoid using this system call.</p>
<p>These are the raw system call interfaces, meant for internal thread library use.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The <b>RLIMIT_SIGPENDING</b> resource limit was reached and <i>sig</i> is a real-time signal.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>Insufficient kernel memory was available and <i>sig</i> is a real-time signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid thread ID, thread group ID, or signal was specified.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Permission denied. For the required permissions, see <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No process with the specified thread ID (and thread group ID) exists.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>tkill</b>()</dt> 
<dd>Linux 2.4.19 / 2.5.4.</dd> 
<dt><b>tgkill</b>()</dt> 
<dd>Linux 2.5.75, glibc 2.30.</dd>
</dl> <h2>NOTES</h2>
<p>See the description of <b>CLONE_THREAD</b> in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) for an explanation of thread groups.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2)</p>
