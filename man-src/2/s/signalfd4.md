---

title: "signalfd4(2)"
name: "signalfd4"
section: "2"
letter: "s"
url: "/docs/linux/man/2-signalfd4/"
description: "signalfd – create a file descriptor for accepting signals"
---

<p>signalfd – create a file descriptor for accepting signals</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/signalfd.h&gt;
int signalfd(int fd, const sigset_t *mask, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>signalfd</b>() creates a file descriptor that can be used to accept signals targeted at the caller. This provides an alternative to the use of a signal handler or <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), and has the advantage that the file descriptor may be monitored by <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</p>
<p>The <i>mask</i> argument specifies the set of signals that the caller wishes to accept via the file descriptor. This argument is a signal set whose contents can be initialized using the macros described in <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3). Normally, the set of signals to be received via the file descriptor should be blocked using <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), to prevent the signals being handled according to their default dispositions. It is not possible to receive <b>SIGKILL</b> or <b>SIGSTOP</b> signals via a signalfd file descriptor; these signals are silently ignored if specified in <i>mask</i>.</p>
<p>If the <i>fd</i> argument is -1, then the call creates a new file descriptor and associates the signal set specified in <i>mask</i> with that file descriptor. If <i>fd</i> is not -1, then it must specify a valid existing signalfd file descriptor, and <i>mask</i> is used to replace the signal set associated with that file descriptor.</p>
<p>Starting with Linux 2.6.27, the following values may be bitwise ORed in <i>flags</i> to change the behavior of <b>signalfd</b>():</p>
<dl> 
<dt><b>SFD_NONBLOCK</b></dt> 
<dd>Set the <b>O_NONBLOCK</b> file status flag on the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) referred to by the new file descriptor. Using this flag saves extra calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) to achieve the same result.</dd> 
<dt><b>SFD_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl>
<p>Up to Linux 2.6.26, the <i>flags</i> argument is unused, and must be specified as zero.</p>
<p><b>signalfd</b>() returns a file descriptor that supports the following operations:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-read/">read</a></b>(2)</dt> 
<dd>If one or more of the signals specified in <i>mask</i> is pending for the process, then the buffer supplied to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is used to return one or more <i>signalfd_siginfo</i> structures (see below) that describe the signals. The <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns information for as many signals as are pending and will fit in the supplied buffer. The buffer must be at least <i>sizeof(struct signalfd_siginfo)</i> bytes. The return value of the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is the total number of bytes read.</dd>
<dd>As a consequence of the <b><a href="/docs/linux/man/2-read/">read</a></b>(2), the signals are consumed, so that they are no longer pending for the process (i.e., will not be caught by signal handlers, and cannot be accepted using <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2)).</dd> 
 
<dd>If none of the signals in <i>mask</i> is pending for the process, then the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) either blocks until one of the signals in <i>mask</i> is generated for the process, or fails with the error <b>EAGAIN</b> if the file descriptor has been made nonblocking.</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/2-poll/">poll</a></b>(2)</dt> 
 
<dt><b><a href="/docs/linux/man/2-select/">select</a></b>(2)</dt> 
 
<dt>(and similar)</dt> 
<dd>The file descriptor is readable (the <b><a href="/docs/linux/man/2-select/">select</a></b>(2) <i>readfds</i> argument; the <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) <b>POLLIN</b> flag) if one or more of the signals in <i>mask</i> is pending for the process.</dd>
<dd>The signalfd file descriptor also supports the other file-descriptor multiplexing APIs: <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/2-close/">close</a></b>(2)</dt> 
<dd>When the file descriptor is no longer required it should be closed. When all file descriptors associated with the same signalfd object have been closed, the resources for object are freed by the kernel.</dd>
</dl> <h3>The signalfd_siginfo structure</h3>
<p>The format of the <i>signalfd_siginfo</i> structure(s) returned by <b><a href="/docs/linux/man/2-read/">read</a></b>(2)s from a signalfd file descriptor is as follows:</p>

<pre>struct signalfd_siginfo {
    uint32_t ssi_signo;    /* Signal number */
    int32_t  ssi_errno;    /* Error number (unused) */
    int32_t  ssi_code;     /* Signal code */
    uint32_t ssi_pid;      /* PID of sender */
    uint32_t ssi_uid;      /* Real UID of sender */
    int32_t  ssi_fd;       /* File descriptor (SIGIO) */
    uint32_t ssi_tid;      /* Kernel timer ID (POSIX timers)
    uint32_t ssi_band;     /* Band event (SIGIO) */
    uint32_t ssi_overrun;  /* POSIX timer overrun count */
    uint32_t ssi_trapno;   /* Trap number that caused signal */
    int32_t  ssi_status;   /* Exit status or signal (SIGCHLD) */
    int32_t  ssi_int;      /* Integer sent by sigqueue(3) */
    uint64_t ssi_ptr;      /* Pointer sent by sigqueue(3) */
    uint64_t ssi_utime;    /* User CPU time consumed (SIGCHLD) */
    uint64_t ssi_stime;    /* System CPU time consumed
                              (SIGCHLD) */
    uint64_t ssi_addr;     /* Address that generated signal
                              (for hardware-generated signals) */
    uint16_t ssi_addr_lsb; /* Least significant bit of address
                              (SIGBUS; since Linux 2.6.37) */
    uint8_t  pad[<i>X</i>];       /* Pad size to 128 bytes (allow for
                              additional fields in the future) */
};
</pre><p>Each of the fields in this structure is analogous to the similarly named field in the <i>siginfo_t</i> structure. The <i>siginfo_t</i> structure is described in <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2). Not all fields in the returned <i>signalfd_siginfo</i> structure will be valid for a specific signal; the set of valid fields can be determined from the value returned in the <i>ssi_code</i> field. This field is the analog of the <i>siginfo_t</i> <i>si_code</i> field; see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) for details.</p> <h3>fork(2) semantics</h3>
<p>After a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), the child inherits a copy of the signalfd file descriptor. A <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from the file descriptor in the child will return information about signals queued to the child.</p> <h3>Semantics of file descriptor passing</h3>
<p>As with other file descriptors, signalfd file descriptors can be passed to another process via a UNIX domain socket (see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)). In the receiving process, a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from the received file descriptor will return information about signals queued to that process.</p> <h3>execve(2) semantics</h3>
<p>Just like any other file descriptor, a signalfd file descriptor remains open across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), unless it has been marked for close-on-exec (see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)). Any signals that were available for reading before the <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) remain available to the newly loaded program. (This is analogous to traditional signal semantics, where a blocked signal that is pending remains pending across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).)</p> <h3>Thread semantics</h3>
<p>The semantics of signalfd file descriptors in a multithreaded program mirror the standard semantics for signals. In other words, when a thread reads from a signalfd file descriptor, it will read the signals that are directed to the thread itself and the signals that are directed to the process (i.e., the entire thread group). (A thread will not be able to read signals that are directed to other threads in the process.)</p> <h3>epoll(7) semantics</h3>
<p>If a process adds (via <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2)) a signalfd file descriptor to an <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) instance, then <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) returns events only for signals sent to that process. In particular, if the process then uses <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) to create a child process, then the child will be able to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) signals that are sent to it using the signalfd file descriptor, but <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) will <b>not</b> indicate that the signalfd file descriptor is ready. In this scenario, a possible workaround is that after the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), the child process can close the signalfd file descriptor that it inherited from the parent process and then create another signalfd file descriptor and add it to the epoll instance. Alternatively, the parent and the child could delay creating their (separate) signalfd file descriptors and adding them to the epoll instance until after the call to <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>signalfd</b>() returns a signalfd file descriptor; this is either a new file descriptor (if <i>fd</i> was -1), or <i>fd</i> if <i>fd</i> was a valid signalfd file descriptor. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fd</i> file descriptor is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is not a valid signalfd file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is invalid; or, in Linux 2.6.26 or earlier, <i>flags</i> is nonzero.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>Could not mount (internal) anonymous inode device.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to create a new signalfd file descriptor.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>The underlying Linux system call requires an additional argument, <i>size_t sizemask</i>, which specifies the size of the <i>mask</i> argument. The glibc <b>signalfd</b>() wrapper function does not include this argument, since it provides the required value for the underlying system call.</p>
<p>There are two underlying Linux system calls: <b>signalfd</b>() and the more recent <b>signalfd4</b>(). The former system call does not implement a <i>flags</i> argument. The latter system call implements the <i>flags</i> values described above. Starting with glibc 2.9, the <b>signalfd</b>() wrapper function will use <b>signalfd4</b>() where it is available.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>signalfd</b>()</dt> 
<dd>Linux 2.6.22, glibc 2.8.</dd> 
<dt><b>signalfd4</b>()</dt> 
<dd>Linux 2.6.27.</dd>
</dl> <h2>NOTES</h2>
<p>A process can create multiple signalfd file descriptors. This makes it possible to accept different signals on different file descriptors. (This may be useful if monitoring the file descriptors using <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7): the arrival of different signals will make different file descriptors ready.) If a signal appears in the <i>mask</i> of more than one of the file descriptors, then occurrences of that signal can be read (once) from any one of the file descriptors.</p>
<p>Attempts to include <b>SIGKILL</b> and <b>SIGSTOP</b> in <i>mask</i> are silently ignored.</p>
<p>The signal mask employed by a signalfd file descriptor can be viewed via the entry for the corresponding file descriptor in the process's <i>/proc/</i>pid<i>/fdinfo</i> directory. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for further details.</p> <h3>Limitations</h3>
<p>The signalfd mechanism can't be used to receive signals that are synchronously generated, such as the <b>SIGSEGV</b> signal that results from accessing an invalid memory address or the <b>SIGFPE</b> signal that results from an arithmetic error. Such signals can be caught only via signal handler.</p>
<p>As described above, in normal usage one blocks the signals that will be accepted via <b>signalfd</b>(). If spawning a child process to execute a helper program (that does not need the signalfd file descriptor), then, after the call to <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), you will normally want to unblock those signals before calling <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), so that the helper program can see any signals that it expects to see. Be aware, however, that this won't be possible in the case of a helper program spawned behind the scenes by any library function that the program may call. In such cases, one must fall back to using a traditional signal handler that writes to a file descriptor monitored by <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</p> <h2>BUGS</h2>
<p>Before Linux 2.6.25, the <i>ssi_ptr</i> and <i>ssi_int</i> fields are not filled in with the data accompanying a signal sent by <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>The program below accepts the signals <b>SIGINT</b> and <b>SIGQUIT</b> via a signalfd file descriptor. The program terminates after accepting a <b>SIGQUIT</b> signal. The following shell session demonstrates the use of the program:</p>

<pre>$<b> ./signalfd_demo</b>
<b>^C</b>                   # Control-C generates SIGINT
Got SIGINT
<b>^C</b>
Got SIGINT
<b>^\</b>                    # Control-\ generates SIGQUIT
Got SIGQUIT
$
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/signalfd.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(void)
{
    int                      sfd;
    ssize_t                  s;
    sigset_t                 mask;
    struct signalfd_siginfo  fdsi;
    sigemptyset(&amp;mask);
    sigaddset(&amp;mask, SIGINT);
    sigaddset(&amp;mask, SIGQUIT);
    /* Block signals so that they aren't handled
       according to their default dispositions.  */
    if (sigprocmask(SIG_BLOCK, &amp;mask, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigprocmask&quot;);
    sfd = signalfd(-1, &amp;mask, 0);
    if (sfd == -1)
        err(EXIT_FAILURE, &quot;signalfd&quot;);
    for (;;) {
        s = read(sfd, &amp;fdsi, sizeof(fdsi));
        if (s != sizeof(fdsi))
            err(EXIT_FAILURE, &quot;read&quot;);
        if (fdsi.ssi_signo == SIGINT) {
            printf(&quot;Got SIGINT\n&quot;);
        } else if (fdsi.ssi_signo == SIGQUIT) {
            printf(&quot;Got SIGQUIT\n&quot;);
            exit(EXIT_SUCCESS);
        } else {
            printf(&quot;Read unexpected signal\n&quot;);
        }
    }
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
