---
title: "rfork(2)"
name: "rfork"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rfork/"
description: "rfork – manipulate process resources"
---

<p><code>rfork</code> – manipulate process resources</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t
rfork(int flags);</code></pre><h2>DESCRIPTION</h2>
<p>Forking, vforking or rforking are the only ways new processes are created. The <var>flags</var> argument to <code>rfork</code>() selects which resources of the invoking process (parent) are shared by the new process (child) or initialized to their default values. The resources include the open file descriptor table (which, when shared, permits processes to open and close files for other processes), and open files. The <var>flags</var> argument is either <code>RFSPAWN</code> or the logical OR of some subset of:</p>
<dl> 
<dt><code>RFPROC</code></dt> 
<dd>If set a new process is created; otherwise changes affect the current process.</dd> 
<dt><code>RFNOWAIT</code></dt> 
<dd>If set, the child process will be dissociated from the parent. Upon exit the child will not leave a status for the parent to collect. See <a href="/docs/linux/man/2-wait/">wait</a>(2).</dd> 
<dt><code>RFFDG</code></dt> 
<dd>If set, the invoker's file descriptor table (see <a href="/docs/linux/man/2-intro/">intro</a>(2)) is copied; otherwise the two processes share a single table.</dd> 
<dt><code>RFCFDG</code></dt> 
<dd>If set, the new process starts with a clean file descriptor table. Is mutually exclusive with <code>RFFDG</code>.</dd> 
<dt><code>RFTHREAD</code></dt> 
<dd>If set, the new process shares file descriptor to process leaders table with its parent. Only applies when neither <code>RFFDG</code> nor <code>RFCFDG</code> are set.</dd> 
<dt><code>RFMEM</code></dt> 
<dd>If set, the kernel will force sharing of the entire address space, typically by sharing the hardware page table directly. The child will thus inherit and share all the segments the parent process owns, whether they are normally shareable or not. The stack segment is not split (both the parent and child return on the same stack) and thus <code>rfork</code>() with the RFMEM flag may not generally be called directly from high level languages including C. May be set only with <code>RFPROC</code>. A helper function is provided to assist with this problem and will cause the new process to run on the provided stack. See rfork_thread(3) for information. Note that a lot of code will not run correctly in such an environment.</dd> 
<dt><code>RFSIGSHARE</code></dt> 
<dd>If set, the kernel will force sharing the sigacts structure between the child and the parent.</dd> 
<dt><code>RFTSIGZMB</code></dt> 
<dd>If set, the kernel will deliver a specified signal to the parent upon the child exit, instead of default SIGCHLD. The signal number <code>signum</code> is specified by oring the <code>RFTSIGFLAGS(signum)</code> expression into <var>flags</var>. Specifying signal number 0 disables signal delivery upon the child exit.</dd> 
<dt><code>RFLINUXTHPN</code></dt> 
<dd>If set, the kernel will deliver SIGUSR1 instead of SIGCHLD upon thread exit for the child. This is intended to mimic certain Linux clone behaviour.</dd>
</dl>
<p>File descriptors in a shared file descriptor table are kept open until either they are explicitly closed or all processes sharing the table exit.</p>
<p>If <code>RFSPAWN</code> is passed, <code>rfork</code> will use <a href="/docs/linux/man/2-vfork/">vfork</a>(2) semantics but reset all signal actions in the child to default. This flag is used by the <a href="/docs/linux/man/3-posix_spawn/">posix_spawn</a>(3) implementation in libc.</p>
<p>If <code>RFPROC</code> is set, the value returned in the parent process is the process id of the child process; the value returned in the child is zero. Without <code>RFPROC</code>, the return value is zero. Process id's range from 1 to the maximum integer (<var>int</var>) value. The <code>rfork</code>() system call will sleep, if necessary, until required process resources are available.</p>
<p>The <code>fork</code>() system call can be implemented as a call to <code>rfork</code>(<var>RFFDG | RFPROC</var>) but is not for backwards compatibility.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>rfork</code>() returns a value of 0 to the child process and returns the process ID of the child process to the parent process. Otherwise, a value of -1 is returned to the parent process, no child process is created, and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>rfork</code>() system call will fail and no child process will be created if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The system-imposed limit on the total number of processes under execution would be exceeded. The limit is given by the sysctl(3) MIB variable <code>KERN_MAXPROC</code>. (The limit is actually ten less than this except for the super user).</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The user is not the super user, and the system-imposed limit on the total number of processes under execution by a single user would be exceeded. The limit is given by the sysctl(3) MIB variable <code>KERN_MAXPROCPERUID</code>.</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The user is not the super user, and the soft resource limit corresponding to the <var>resource</var> argument <code>RLIMIT_NOFILE</code> would be exceeded (see <a href="/docs/linux/man/2-getrlimit/">getrlimit</a>(2)).</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Both the RFFDG and the RFCFDG flags were specified.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Any flags not listed above were specified.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid signal number was specified.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>There is insufficient swap space for the new process.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-intro/">intro</a>(2), minherit(2), <a href="/docs/linux/man/2-vfork/">vfork</a>(2), <a href="/docs/linux/man/3-pthread_create/">pthread_create</a>(3), rfork_thread(3)</p> <h2>HISTORY</h2>
<p>The <code>rfork</code>() function first appeared in Plan9.</p>
