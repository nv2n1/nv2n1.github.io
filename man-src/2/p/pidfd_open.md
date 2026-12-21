---

title: "pidfd_open(2)"
name: "pidfd_open"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pidfd_open/"
description: "pidfd_open – obtain a file descriptor that refers to a task"
---

<p>pidfd_open – obtain a file descriptor that refers to a task</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_pidfd_open, pid_t pid, unsigned int flags);</code></pre><p>Note: glibc provides no wrapper for pidfd_open(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>pidfd_open</b>() system call creates a file descriptor that refers to the task referenced by <i>pid</i>. The file descriptor is returned as the function result; the close-on-exec flag is set on the file descriptor.</p>
<p>The <i>flags</i> argument either has the value 0, or contains the following flags:</p>
<dl> 
<dt><b>PIDFD_NONBLOCK</b> (since Linux 5.10)</dt> 
<dd>Return a nonblocking file descriptor. If the task referred to by the file descriptor has not yet terminated, then an attempt to wait on the file descriptor using <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2) will immediately return the error <b>EAGAIN</b> rather than blocking.</dd> 
<dt><b>PIDFD_THREAD</b> (since Linux 6.9)</dt> 
<dd>Create a file descriptor that refers to a specific thread, rather than a process (thread-group leader). If this flag is not set, <i>pid</i> must refer to a process.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>pidfd_open</b>() returns a file descriptor (a nonnegative integer). On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is not valid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>pid</i> is not valid.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached (see the description of <b>RLIMIT_NOFILE</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The anonymous inode filesystem is not available in this kernel.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The process specified by <i>pid</i> does not exist.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.3.</p> <h2>NOTES</h2>
<p>The following code sequence can be used to obtain a file descriptor for the child of <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2):</p>

<pre>pid = fork();
if (pid &gt; 0) {     /* If parent */
    pidfd = pidfd_open(pid, 0);
    ...
}
</pre><p>Even if the child has already terminated by the time of the <b>pidfd_open</b>() call, its PID will not have been recycled and the returned file descriptor will refer to the resulting zombie process. Note, however, that this is guaranteed only if the following conditions hold true:</p>
<dl> 
<dt>•</dt> 
<dd>the disposition of <b>SIGCHLD</b> has not been explicitly set to <b>SIG_IGN</b> (see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2));</dd> 
<dt>•</dt> 
<dd>the <b>SA_NOCLDWAIT</b> flag was not specified while establishing a handler for <b>SIGCHLD</b> or while setting the disposition of that signal to <b>SIG_DFL</b> (see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)); and</dd> 
<dt>•</dt> 
<dd>the zombie process was not reaped elsewhere in the program (e.g., either by an asynchronously executed signal handler or by <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) or similar in another thread).</dd>
</dl>
<p>If any of these conditions does not hold, then the child process (along with a PID file descriptor that refers to it) should instead be created using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) with the <b>CLONE_PIDFD</b> flag.</p> <h3>Use cases for PID file descriptors</h3>
<p>A PID file descriptor returned by <b>pidfd_open</b>() (or by <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) with the <b>CLONE_PID</b> flag) can be used for the following purposes:</p>
<dl> 
<dt>•</dt> 
<dd>The <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2) system call can be used to send a signal to the process referred to by a PID file descriptor.</dd> 
<dt>•</dt> 
<dd>A PID file descriptor can be monitored using <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</dd> 
 
<dd>When the task that it refers to terminates and becomes a zombie, these interfaces indicate the file descriptor as readable (<b>EPOLLIN</b>). When the task is reaped, these interfaces produce a hangup event (<b>EPOLLHUP</b>).</dd> 
 
<dd>Note, however, that in the current implementation, nothing can be read from the file descriptor (<b><a href="/docs/linux/man/2-read/">read</a></b>(2) on the file descriptor fails with the error <b>EINVAL</b>). The polling behavior depends on whether <b>PIDFD_THREAD</b> flag was used when obtaining the file descriptor:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>With <b>PIDFD_THREAD</b>, the file descriptor becomes readable when the task exits and becomes a zombie, even if the thread-group is not empty.</dd> 
<dt>•</dt> 
<dd>Without <b>PIDFD_THREAD</b>, the file descriptor becomes readable only when the last thread in the thread group exits.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>If the PID file descriptor refers to a child of the calling process, then it can be waited on using <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2).</dd> 
<dt>•</dt> 
<dd>The <b><a href="/docs/linux/man/2-pidfd_getfd/">pidfd_getfd</a></b>(2) system call can be used to obtain a duplicate of a file descriptor of another process referred to by a PID file descriptor.</dd> 
<dt>•</dt> 
<dd>A PID file descriptor can be used as the argument of <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2) in order to move into one or more of the same namespaces as the process referred to by the file descriptor.</dd> 
<dt>•</dt> 
<dd>A PID file descriptor can be used as the argument of <b>process_madvise</b>(2) in order to provide advice on the memory usage patterns of the process referred to by the file descriptor.</dd>
</dl>
<p>The <b>pidfd_open</b>() system call is the preferred way of obtaining a PID file descriptor for an already existing process. The alternative is to obtain a file descriptor by opening a <i>/proc/</i>pid directory. However, the latter technique is possible only if the <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) filesystem is mounted; furthermore, the file descriptor obtained in this way is <i>not</i> pollable and can't be waited on with <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2).</p> <h2>EXAMPLES</h2>
<p>The program below opens a PID file descriptor for the process whose PID is specified as its command-line argument. It then uses <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) to monitor the file descriptor for process exit, as indicated by an <b>EPOLLIN</b> event.</p> <h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;poll.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
static int
pidfd_open(pid_t pid, unsigned int flags)
{
    return syscall(SYS_pidfd_open, pid, flags);
}
int
main(int argc, char *argv[])
{
    int            pidfd, ready;
    struct pollfd  pollfd;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;pid&gt;\n&quot;, argv[0]);
        exit(EXIT_SUCCESS);
    }
    pidfd = pidfd_open(atoi(argv[1]), 0);
    if (pidfd == -1) {
        perror(&quot;pidfd_open&quot;);
        exit(EXIT_FAILURE);
    }
    pollfd.fd = pidfd;
    pollfd.events = POLLIN;
    ready = poll(&amp;pollfd, 1, -1);
    if (ready == -1) {
        perror(&quot;poll&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Events (%#x): POLLIN is %sset\n&quot;, pollfd.revents,
           (pollfd.revents &amp; POLLIN) ? &quot;&quot; : &quot;not &quot;);
    close(pidfd);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_getfd/">pidfd_getfd</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b>process_madvise</b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2), <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>
