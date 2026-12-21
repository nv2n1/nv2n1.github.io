---

title: "pidfd_getfd(2)"
name: "pidfd_getfd"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pidfd_getfd/"
description: "pidfd_getfd – obtain a duplicate of another process's file descriptor"
---

<p>pidfd_getfd – obtain a duplicate of another process's file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_pidfd_getfd, int pidfd, int targetfd,
            unsigned int flags);</code></pre><p>Note: glibc provides no wrapper for pidfd_getfd(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>pidfd_getfd</b>() system call allocates a new file descriptor in the calling process. This new file descriptor is a duplicate of an existing file descriptor, <i>targetfd</i>, in the process referred to by the PID file descriptor <i>pidfd</i>.</p>
<p>The duplicate file descriptor refers to the same open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) as the original file descriptor in the process referred to by <i>pidfd</i>. The two file descriptors thus share file status flags and file offset. Furthermore, operations on the underlying file object (for example, assigning an address to a socket object using <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2)) can equally be performed via the duplicate file descriptor.</p>
<p>The close-on-exec flag (<b>FD_CLOEXEC</b>; see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) is set on the file descriptor returned by <b>pidfd_getfd</b>().</p>
<p>The <i>flags</i> argument is reserved for future use. Currently, it must be specified as 0.</p>
<p>Permission to duplicate another process's file descriptor is governed by a ptrace access mode <b>PTRACE_MODE_ATTACH_REALCREDS</b> check (see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pidfd_getfd</b>() returns a file descriptor (a nonnegative integer). On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>pidfd</i> is not a valid PID file descriptor.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>targetfd</i> is not an open file descriptor in the process referred to by <i>pidfd</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is not 0.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached (see the description of <b>RLIMIT_NOFILE</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process did not have <b>PTRACE_MODE_ATTACH_REALCREDS</b> permissions (see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)) over the process referred to by <i>pidfd</i>.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The process referred to by <i>pidfd</i> does not exist (i.e., it has terminated and been waited on).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.6.</p> <h2>NOTES</h2>
<p>For a description of PID file descriptors, see <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2).</p>
<p>The effect of <b>pidfd_getfd</b>() is similar to the use of <b>SCM_RIGHTS</b> messages described in <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7), but differs in the following respects:</p>
<dl> 
<dt>•</dt> 
<dd>In order to pass a file descriptor using an <b>SCM_RIGHTS</b> message, the two processes must first establish a UNIX domain socket connection.</dd> 
<dt>•</dt> 
<dd>The use of <b>SCM_RIGHTS</b> requires cooperation on the part of the process whose file descriptor is being copied. By contrast, no such cooperation is necessary when using <b>pidfd_getfd</b>().</dd> 
<dt>•</dt> 
<dd>The ability to use <b>pidfd_getfd</b>() is restricted by a <b>PTRACE_MODE_ATTACH_REALCREDS</b> ptrace access mode check.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone3/">clone3</a></b>(2), <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2), <b><a href="/docs/linux/man/2-kcmp/">kcmp</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2)</p>
