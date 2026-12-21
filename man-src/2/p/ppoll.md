---

title: "ppoll(2)"
name: "ppoll"
section: "2"
letter: "p"
url: "/docs/linux/man/2-ppoll/"
description: "poll, ppoll – wait for some event on a file descriptor"
---

<p>poll, ppoll – wait for some event on a file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;poll.h&gt;
int poll(struct pollfd *fds, nfds_t nfds, int timeout);
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;poll.h&gt;
int ppoll(struct pollfd *fds, nfds_t nfds,
          const struct timespec *_Nullable tmo_p,
          const sigset_t *_Nullable sigmask);</code></pre><h2>DESCRIPTION</h2>
<p><b>poll</b>() performs a similar task to <b><a href="/docs/linux/man/2-select/">select</a></b>(2): it waits for one of a set of file descriptors to become ready to perform I/O. The Linux-specific <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) API performs a similar task, but offers features beyond those found in <b>poll</b>().</p>
<p>The set of file descriptors to be monitored is specified in the <i>fds</i> argument, which is an array of structures of the following form:</p>

<pre>struct pollfd {
    int   fd;         /* file descriptor */
    short events;     /* requested events */
    short revents;    /* returned events */
};
</pre><p>The caller should specify the number of items in the <i>fds</i> array in <i>nfds</i>.</p>
<p>The field <i>fd</i> contains a file descriptor for an open file. If this field is negative, then the corresponding <i>events</i> field is ignored and the <i>revents</i> field returns zero. (This provides an easy way of ignoring a file descriptor for a single <b>poll</b>() call: simply set the <i>fd</i> field to its bitwise complement.)</p>
<p>The field <i>events</i> is an input parameter, a bit mask specifying the events the application is interested in for the file descriptor <i>fd</i>. This field may be specified as zero, in which case the only events that can be returned in <i>revents</i> are <b>POLLHUP</b>, <b>POLLERR</b>, and <b>POLLNVAL</b> (see below).</p>
<p>The field <i>revents</i> is an output parameter, filled by the kernel with the events that actually occurred. The bits returned in <i>revents</i> can include any of those specified in <i>events</i>, or one of the values <b>POLLERR</b>, <b>POLLHUP</b>, or <b>POLLNVAL</b>. (These three bits are meaningless in the <i>events</i> field, and will be set in the <i>revents</i> field whenever the corresponding condition is true.)</p>
<p>If none of the events requested (and no error) has occurred for any of the file descriptors, then <b>poll</b>() blocks until one of the events occurs.</p>
<p>The <i>timeout</i> argument specifies the number of milliseconds that <b>poll</b>() should block waiting for a file descriptor to become ready. The call will block until either:</p>
<dl> 
<dt>•</dt> 
<dd>a file descriptor becomes ready;</dd> 
<dt>•</dt> 
<dd>the call is interrupted by a signal handler; or</dd> 
<dt>•</dt> 
<dd>the timeout expires.</dd>
</dl>
<p>Being &quot;ready&quot; means that the requested operation will not block; thus, <b>poll</b>()ing regular files, block devices, and other files with no reasonable polling semantic <i>always</i> returns instantly as ready to read and write.</p>
<p>Note that the <i>timeout</i> interval will be rounded up to the system clock granularity, and kernel scheduling delays mean that the blocking interval may overrun by a small amount. Specifying a negative value in <i>timeout</i> means an infinite timeout. Specifying a <i>timeout</i> of zero causes <b>poll</b>() to return immediately, even if no file descriptors are ready.</p>
<p>The bits that may be set/returned in <i>events</i> and <i>revents</i> are defined in <i>&lt;poll.h&gt;</i>:</p>
<dl> 
<dt><b>POLLIN</b></dt> 
<dd>There is data to read.</dd> 
<dt><b>POLLPRI</b></dt> 
<dd>There is some exceptional condition on the file descriptor. Possibilities include:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>There is out-of-band data on a TCP socket (see <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7)).</dd> 
<dt>•</dt> 
<dd>A pseudoterminal master in packet mode has seen a state change on the slave (see <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2)).</dd> 
<dt>•</dt> 
<dd>A <i>cgroup.events</i> file has been modified (see <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7)).</dd>
</dl> <dl> 
<dt><b>POLLOUT</b></dt> 
<dd>Writing is now possible, though a write larger than the available space in a socket or pipe will still block (unless <b>O_NONBLOCK</b> is set).</dd> 
<dt><b>POLLRDHUP</b> (since Linux 2.6.17)</dt> 
<dd>Stream socket peer closed connection, or shut down writing half of connection. The <b>_GNU_SOURCE</b> feature test macro must be defined (before including <i>any</i> header files) in order to obtain this definition.</dd> 
<dt><b>POLLERR</b></dt> 
<dd>Error condition (only returned in <i>revents</i>; ignored in <i>events</i>). This bit is also set for a file descriptor referring to the write end of a pipe when the read end has been closed.</dd> 
<dt><b>POLLHUP</b></dt> 
<dd>Hang up (only returned in <i>revents</i>; ignored in <i>events</i>). Note that when reading from a channel such as a pipe or a stream socket, this event merely indicates that the peer closed its end of the channel. Subsequent reads from the channel will return 0 (end of file) only after all outstanding data in the channel has been consumed.</dd> 
<dt><b>POLLNVAL</b></dt> 
<dd>Invalid request: <i>fd</i> not open (only returned in <i>revents</i>; ignored in <i>events</i>).</dd>
</dl>
<p>When compiling with <b>_XOPEN_SOURCE</b> defined, one also has the following, which convey no further information beyond the bits listed above:</p>
<dl> 
<dt><b>POLLRDNORM</b></dt> 
<dd>Equivalent to <b>POLLIN</b>.</dd> 
<dt><b>POLLRDBAND</b></dt> 
<dd>Priority band data can be read (generally unused on Linux).</dd> 
<dt><b>POLLWRNORM</b></dt> 
<dd>Equivalent to <b>POLLOUT</b>.</dd> 
<dt><b>POLLWRBAND</b></dt> 
<dd>Priority data may be written.</dd>
</dl>
<p>Linux also knows about, but does not use <b>POLLMSG</b>.</p> <h3>ppoll()</h3>
<p>The relationship between <b>poll</b>() and <b>ppoll</b>() is analogous to the relationship between <b><a href="/docs/linux/man/2-select/">select</a></b>(2) and <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2): like <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b>ppoll</b>() allows an application to safely wait until either a file descriptor becomes ready or until a signal is caught.</p>
<p>Other than the difference in the precision of the <i>timeout</i> argument, the following <b>ppoll</b>() call:</p>

<pre>ready = ppoll(&amp;fds, nfds, tmo_p, &amp;sigmask);
</pre><p>is nearly equivalent to <i>atomically</i> executing the following calls:</p>

<pre>sigset_t origmask;
int timeout;
timeout = (tmo_p == NULL) ? -1 :
          (tmo_p-&gt;tv_sec * 1000 + tmo_p-&gt;tv_nsec / 1000000);
pthread_sigmask(SIG_SETMASK, &amp;sigmask, &amp;origmask);
ready = poll(&amp;fds, nfds, timeout);
pthread_sigmask(SIG_SETMASK, &amp;origmask, NULL);
</pre><p>The above code segment is described as <i>nearly</i> equivalent because whereas a negative <i>timeout</i> value for <b>poll</b>() is interpreted as an infinite timeout, a negative value expressed in <i>*tmo_p</i> results in an error from <b>ppoll</b>().</p>
<p>See the description of <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2) for an explanation of why <b>ppoll</b>() is necessary.</p>
<p>If the <i>sigmask</i> argument is specified as NULL, then no signal mask manipulation is performed (and thus <b>ppoll</b>() differs from <b>poll</b>() only in the precision of the <i>timeout</i> argument).</p>
<p>The <i>tmo_p</i> argument specifies an upper limit on the amount of time that <b>ppoll</b>() will block. This argument is a pointer to a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure.</p>
<p>If <i>tmo_p</i> is specified as NULL, then <b>ppoll</b>() can block indefinitely.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>poll</b>() returns a nonnegative value which is the number of elements in the <i>pollfds</i> whose <i>revents</i> fields have been set to a nonzero value (indicating an event or an error). A return value of zero indicates that the system call timed out before any file descriptors became ready.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>fds</i> points outside the process's accessible address space. The array given as argument was not contained in the calling program's address space.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal occurred before any requested event; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>nfds</i> value exceeds the <b>RLIMIT_NOFILE</b> value.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>ppoll</b>()) The timeout value expressed in <i>*tmo_p</i> is invalid (negative).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Unable to allocate memory for kernel data structures.</dd>
</dl> <h2>VERSIONS</h2>
<p>On some other UNIX systems, <b>poll</b>() can fail with the error <b>EAGAIN</b> if the system fails to allocate kernel-internal resources, rather than <b>ENOMEM</b> as Linux does. POSIX permits this behavior. Portable programs may wish to check for <b>EAGAIN</b> and loop, just as with <b>EINTR</b>.</p>
<p>Some implementations define the nonstandard constant <b>INFTIM</b> with the value -1 for use as a <i>timeout</i> for <b>poll</b>(). This constant is not provided in glibc.</p> <h3>C library/kernel differences</h3>
<p>The Linux <b>ppoll</b>() system call modifies its <i>tmo_p</i> argument. However, the glibc wrapper function hides this behavior by using a local variable for the timeout argument that is passed to the system call. Thus, the glibc <b>ppoll</b>() function does not modify its <i>tmo_p</i> argument.</p>
<p>The raw <b>ppoll</b>() system call has a fifth argument, <i>size_t sigsetsize</i>, which specifies the size in bytes of the <i>sigmask</i> argument. The glibc <b>ppoll</b>() wrapper function specifies this argument as a fixed value (equal to <i>sizeof(kernel_sigset_t)</i>). See <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) for a discussion on the differences between the kernel and the libc notion of the sigset.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>poll</b>()</dt> 
<dd>POSIX.1-2001. Linux 2.1.23.</dd>
<dd>On older kernels that lack this system call, the glibc <b>poll</b>() wrapper function provides emulation using <b><a href="/docs/linux/man/2-select/">select</a></b>(2).</dd></dl>
<dl> 
<dt><b>ppoll</b>()</dt> 
<dd>POSIX.1-2024. Linux 2.6.16, glibc 2.4.</dd>
</dl> <h2>NOTES</h2>
<p>The operation of <b>poll</b>() and <b>ppoll</b>() is not affected by the <b>O_NONBLOCK</b> flag.</p>
<p>For a discussion of what may happen if a file descriptor being monitored by <b>poll</b>() is closed in another thread, see <b><a href="/docs/linux/man/2-select/">select</a></b>(2).</p> <h2>BUGS</h2>
<p>See the discussion of spurious readiness notifications under the BUGS section of <b><a href="/docs/linux/man/2-select/">select</a></b>(2).</p> <h2>EXAMPLES</h2>
<p>The program below opens each of the files named in its command-line arguments and monitors the resulting file descriptors for readiness to read (<b>POLLIN</b>). The program loops, repeatedly using <b>poll</b>() to monitor the file descriptors, printing the number of ready file descriptors on return. For each ready file descriptor, the program:</p>
<dl> 
<dt>•</dt> 
<dd>displays the returned <i>revents</i> field in a human-readable form;</dd> 
<dt>•</dt> 
<dd>if the file descriptor is readable, reads some data from it, and displays that data on standard output; and</dd> 
<dt>•</dt> 
<dd>if the file descriptor was not readable, but some other event occurred (presumably <b>POLLHUP</b>), closes the file descriptor.</dd>
</dl>
<p>Suppose we run the program in one terminal, asking it to open a FIFO:</p>

<pre>$<b> mkfifo myfifo</b>;
$<b> ./poll_input myfifo</b>;
</pre><p>In a second terminal window, we then open the FIFO for writing, write some data to it, and close the FIFO:</p>

<pre>$<b> echo aaaaabbbbbccccc &gt; myfifo</b>;
</pre><p>In the terminal where we are running the program, we would then see:</p>

<pre>Opened &quot;myfifo&quot; on fd 3
About to poll()
Ready: 1
  fd=3; events: POLLIN POLLHUP
    read 10 bytes: aaaaabbbbb
About to poll()
Ready: 1
  fd=3; events: POLLIN POLLHUP
    read 6 bytes: ccccc
About to poll()
Ready: 1
  fd=3; events: POLLHUP
    closing fd 3
All file descriptors closed.  Bye.
</pre><p>In the above output, we see that <b>poll</b>() returned three times:</p>
<dl> 
<dt>•</dt> 
<dd>On the first return, the bits returned in the <i>revents</i> field were <b>POLLIN</b>, indicating that the file descriptor is readable, and <b>POLLHUP</b>, indicating that the other end of the FIFO has been closed. The program then consumed some of the available input.</dd> 
<dt>•</dt> 
<dd>The second return from <b>poll</b>() also indicated <b>POLLIN</b> and <b>POLLHUP</b>; the program then consumed the last of the available input.</dd> 
<dt>•</dt> 
<dd>On the final return, <b>poll</b>() indicated only <b>POLLHUP</b> on the FIFO, at which point the file descriptor was closed and the program terminated.</dd>
</dl> <h3>Program source</h3>

<pre>/* poll_input.c
   Licensed under GNU General Public License v2 or later.
*/
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;poll.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int            ready;
    char           buf[10];
    nfds_t         num_open_fds, nfds;
    ssize_t        s;
    struct pollfd  *pfds;
    if (argc &lt; 2) {
       fprintf(stderr, &quot;Usage: %s file...\n&quot;, argv[0]);
       exit(EXIT_FAILURE);
    }
    num_open_fds = nfds = argc - 1;
    pfds = calloc(nfds, sizeof(struct pollfd));
    if (pfds == NULL)
        err(EXIT_FAILURE, &quot;malloc&quot;);
    /* Open each file on command line, and add it to 'pfds' array.  */
    for (nfds_t j = 0; j &lt; nfds; j++) {
        pfds[j].fd = open(argv[j + 1], O_RDONLY);
        if (pfds[j].fd == -1)
            err(EXIT_FAILURE, &quot;open&quot;);
        printf(&quot;Opened \&quot;%s\&quot; on fd %d\n&quot;, argv[j + 1], pfds[j].fd);
        pfds[j].events = POLLIN;
    }
    /* Keep calling poll() as long as at least one file descriptor is
       open.  */
    while (num_open_fds &gt; 0) {
        printf(&quot;About to poll()\n&quot;);
        ready = poll(pfds, nfds, -1);
        if (ready == -1)
            err(EXIT_FAILURE, &quot;poll&quot;);
        printf(&quot;Ready: %d\n&quot;, ready);
        /* Deal with array returned by poll().  */
        for (nfds_t j = 0; j &lt; nfds; j++) {
            if (pfds[j].revents != 0) {
                printf(&quot;  fd=%d; events: %s%s%s\n&quot;, pfds[j].fd,
                       (pfds[j].revents &amp; POLLIN)  ? &quot;POLLIN &quot;  : &quot;&quot;,
                       (pfds[j].revents &amp; POLLHUP) ? &quot;POLLHUP &quot; : &quot;&quot;,
                       (pfds[j].revents &amp; POLLERR) ? &quot;POLLERR &quot; : &quot;&quot;);
                if (pfds[j].revents &amp; POLLIN) {
                    s = read(pfds[j].fd, buf, sizeof(buf));
                    if (s == -1)
                        err(EXIT_FAILURE, &quot;read&quot;);
                    printf(&quot;    read %zd bytes: %.*s\n&quot;,
                           s, (int) s, buf);
                } else {                /* POLLERR | POLLHUP */
                    printf(&quot;    closing fd %d\n&quot;, pfds[j].fd);
                    if (close(pfds[j].fd) == -1)
                        err(EXIT_FAILURE, &quot;close&quot;);
                    num_open_fds--;
                }
            }
        }
    }
    printf(&quot;All file descriptors closed.  Bye.\n&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-restart_syscall/">restart_syscall</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-select_tut/">select_tut</a></b>(2), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
