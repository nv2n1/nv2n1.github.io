---

title: "fork(2)"
name: "fork"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fork/"
description: "fork – create a child process"
---

<p>fork – create a child process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t fork(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>fork</b>() creates a new process by duplicating the calling process. The new process is referred to as the <i>child</i> process. The calling process is referred to as the <i>parent</i> process.</p>
<p>The child process and the parent process run in separate memory spaces. At the time of <b>fork</b>() both memory spaces have the same content. Memory writes, file mappings (<b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)), and unmappings (<b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2)) performed by one of the processes do not affect the other.</p>
<p>The child process is an exact duplicate of the parent process except for the following points:</p>
<dl> 
<dt>•</dt> 
<dd>The child has its own unique process ID, and this PID does not match the ID of any existing process group (<b><a href="/docs/linux/man/2-setpgid/">setpgid</a></b>(2)) or session.</dd> 
<dt>•</dt> 
<dd>The child's parent process ID is the same as the parent's process ID.</dd> 
<dt>•</dt> 
<dd>The child does not inherit its parent's memory locks (<b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-mlockall/">mlockall</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>Process resource utilizations (<b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2)) and CPU time counters (<b><a href="/docs/linux/man/2-times/">times</a></b>(2)) are reset to zero in the child.</dd> 
<dt>•</dt> 
<dd>The child's set of pending signals is initially empty (<b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>The child does not inherit semaphore adjustments from its parent (<b><a href="/docs/linux/man/2-semop/">semop</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>The child does not inherit process-associated record locks from its parent (<b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)). (On the other hand, it does inherit <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) open file description locks and <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locks from its parent.)</dd> 
<dt>•</dt> 
<dd>The child does not inherit timers from its parent (<b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>The child does not inherit outstanding asynchronous I/O operations from its parent (<b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3)), nor does it inherit any asynchronous I/O contexts from its parent (see <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2)).</dd>
</dl>
<p>The process attributes in the preceding list are all specified in POSIX.1. The parent and child also differ with respect to the following Linux-specific process attributes:</p>
<dl> 
<dt>•</dt> 
<dd>The child does not inherit directory change notifications (dnotify) from its parent (see the description of <b>F_NOTIFY</b> in <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>The <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_PDEATHSIG</b> setting is reset so that the child does not receive a signal when its parent terminates.</dd> 
<dt>•</dt> 
<dd>The default timer slack value is set to the parent's current timer slack value. See the description of <b>PR_SET_TIMERSLACK</b> in <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2).</dd> 
<dt>•</dt> 
<dd>Memory mappings that have been marked with the <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) <b>MADV_DONTFORK</b> flag are not inherited across a <b>fork</b>().</dd> 
<dt>•</dt> 
<dd>Memory in address ranges that have been marked with the <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) <b>MADV_WIPEONFORK</b> flag is zeroed in the child after a <b>fork</b>(). (The <b>MADV_WIPEONFORK</b> setting remains in place for those address ranges in the child.)</dd> 
<dt>•</dt> 
<dd>The termination signal of the child is always <b>SIGCHLD</b> (see <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>The port access permission bits set by <b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2) are not inherited by the child; the child must turn on any bits that it requires using <b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2).</dd>
</dl>
<p>Note the following further points:</p>
<dl> 
<dt>•</dt> 
<dd>The child process is created with a single thread—the one that called <b>fork</b>(). The entire virtual address space of the parent is replicated in the child, including the states of mutexes, condition variables, and other pthreads objects; the use of <b>pthread_atfork</b>(3) may be helpful for dealing with problems that this can cause.</dd> 
<dt>•</dt> 
<dd>After a <b>fork</b>() in a multithreaded program, the child can safely call only async-signal-safe functions (see <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7)) until such time as it calls <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd> 
<dt>•</dt> 
<dd>The child inherits copies of the parent's set of open file descriptors. Each file descriptor in the child refers to the same open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) as the corresponding file descriptor in the parent. This means that the two file descriptors share open file status flags, file offset, and signal-driven I/O attributes (see the description of <b>F_SETOWN</b> and <b>F_SETSIG</b> in <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>The child inherits copies of the parent's set of open message queue descriptors (see <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7)). Each file descriptor in the child refers to the same open message queue description as the corresponding file descriptor in the parent. This means that the two file descriptors share the same flags (<i>mq_flags</i>).</dd> 
<dt>•</dt> 
<dd>The child inherits copies of the parent's set of open directory streams (see <b>opendir</b>(3)). POSIX.1 says that the corresponding directory streams in the parent and child <i>may</i> share the directory stream positioning; on Linux/glibc they do not.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, the PID of the child process is returned in the parent, and 0 is returned in the child. On failure, -1 is returned in the parent, no child process is created, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>A system-imposed limit on the number of threads was encountered. There are a number of limits that may trigger this error:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the <b>RLIMIT_NPROC</b> soft resource limit (set via <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)), which limits the number of processes and threads for a real user ID, was reached;</dd> 
<dt>•</dt> 
<dd>the kernel's system-wide limit on the number of processes and threads, <i>/proc/sys/kernel/threads-max</i>, was reached (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5));</dd> 
<dt>•</dt> 
<dd>the maximum number of PIDs, <i>/proc/sys/kernel/pid_max</i>, was reached (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)); or</dd> 
<dt>•</dt> 
<dd>the PID limit (<i>pids.max</i>) imposed by the cgroup &quot;process number&quot; (PIDs) controller was reached.</dd>
</dl> <dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The caller is operating under the <b>SCHED_DEADLINE</b> scheduling policy and does not have the reset-on-fork flag set. See <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd><b>fork</b>() failed to allocate the necessary kernel structures because memory is tight.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt was made to create a child process in a PID namespace whose &quot;init&quot; process has terminated. See <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7).</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>fork</b>() is not supported on this platform (for example, hardware without a Memory-Management Unit).</dd> 
<dt><b>ERESTARTNOINTR</b> (since Linux 2.6.17)</dt> 
<dd>System call was interrupted by a signal and will be restarted. (This can be seen only during a trace.)</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>Since glibc 2.3.3, rather than invoking the kernel's <b>fork</b>() system call, the glibc <b>fork</b>() wrapper that is provided as part of the NPTL threading implementation invokes <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) with flags that provide the same effect as the traditional system call. (A call to <b>fork</b>() is equivalent to a call to <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) specifying <i>flags</i> as just <b>SIGCHLD</b>.) The glibc wrapper invokes any fork handlers that have been established using <b>pthread_atfork</b>(3).</p> <h3>Async-signal safety</h3>
<p><b>_Fork</b>(3) is an async-signal safe variant of <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, POSIX.1-1988.</p> <h2>NOTES</h2>
<p>Under Linux, <b>fork</b>() is implemented using copy-on-write pages, so the only penalty that it incurs is the time and memory required to duplicate the parent's page tables, and to create a unique task structure for the child.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2) and <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) for more examples.</p>

<pre>#include &lt;signal.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(void)
{
    pid_t pid;
    if (signal(SIGCHLD, SIG_IGN) == SIG_ERR) {
        perror(&quot;signal&quot;);
        exit(EXIT_FAILURE);
    }
    pid = fork();
    switch (pid) {
    case -1:
        perror(&quot;fork&quot;);
        exit(EXIT_FAILURE);
    case 0:
        puts(&quot;Child exiting.&quot;);
        fflush(stdout);
        _exit(EXIT_SUCCESS);
    default:
        printf(&quot;Child is PID %jd\n&quot;, (intmax_t) pid);
        puts(&quot;Parent exiting.&quot;);
        exit(EXIT_SUCCESS);
    }
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2), <b>_exit</b>(3), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2), <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b><a href="/docs/linux/man/3-daemon/">daemon</a></b>(3), <b>_Fork</b>(3), <b>pthread_atfork</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
