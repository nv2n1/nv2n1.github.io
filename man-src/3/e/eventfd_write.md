---

title: "eventfd_write(3)"
name: "eventfd_write"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eventfd_write/"
description: "eventfd – create a file descriptor for event notification"
---

<p>eventfd – create a file descriptor for event notification</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/eventfd.h&gt;
int eventfd(unsigned int initval, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>eventfd</b>() creates an &quot;eventfd object&quot; that can be used as an event wait/notify mechanism by user-space applications, and by the kernel to notify user-space applications of events. The object contains an unsigned 64-bit integer (<i>uint64_t</i>) counter that is maintained by the kernel. This counter is initialized with the value specified in the argument <i>initval</i>.</p>
<p>As its return value, <b>eventfd</b>() returns a new file descriptor that can be used to refer to the eventfd object.</p>
<p>The following values may be bitwise ORed in <i>flags</i> to change the behavior of <b>eventfd</b>():</p>
<dl> 
<dt><b>EFD_CLOEXEC</b> (since Linux 2.6.27)</dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd> 
<dt><b>EFD_NONBLOCK</b> (since Linux 2.6.27)</dt> 
<dd>Set the <b>O_NONBLOCK</b> file status flag on the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) referred to by the new file descriptor. Using this flag saves extra calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) to achieve the same result.</dd> 
<dt><b>EFD_SEMAPHORE</b> (since Linux 2.6.30)</dt> 
<dd>Provide semaphore-like semantics for reads from the new file descriptor. See below.</dd>
</dl>
<p>Up to Linux 2.6.26, the <i>flags</i> argument is unused, and must be specified as zero.</p>
<p>The following operations can be performed on the file descriptor returned by <b>eventfd</b>():</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-read/">read</a></b>(2)</dt> 
<dd>Each successful <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns an 8-byte integer. A <b><a href="/docs/linux/man/2-read/">read</a></b>(2) fails with the error <b>EINVAL</b> if the size of the supplied buffer is less than 8 bytes.</dd>
<dd>The value returned by <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is in host byte order—that is, the native byte order for integers on the host machine.</dd> 
 
<dd>The semantics of <b><a href="/docs/linux/man/2-read/">read</a></b>(2) depend on whether the eventfd counter currently has a nonzero value and whether the <b>EFD_SEMAPHORE</b> flag was specified when creating the eventfd file descriptor:</dd></dl> <dl> 
<dt>•</dt> 
<dd>If <b>EFD_SEMAPHORE</b> was not specified and the eventfd counter has a nonzero value, then a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns 8 bytes containing that value, and the counter's value is reset to zero.</dd> 
<dt>•</dt> 
<dd>If <b>EFD_SEMAPHORE</b> was specified and the eventfd counter has a nonzero value, then a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns 8 bytes containing the value 1, and the counter's value is decremented by 1.</dd> 
<dt>•</dt> 
<dd>If the eventfd counter is zero at the time of the call to <b><a href="/docs/linux/man/2-read/">read</a></b>(2), then the call either blocks until the counter becomes nonzero (at which time, the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) proceeds as described above) or fails with the error <b>EAGAIN</b> if the file descriptor has been made nonblocking.</dd>
</dl> <dl> 
<dt><b><a href="/docs/linux/man/2-write/">write</a></b>(2)</dt> 
<dd>A <b><a href="/docs/linux/man/2-write/">write</a></b>(2) call adds the 8-byte integer value supplied in its buffer to the counter. The maximum value that may be stored in the counter is the largest unsigned 64-bit value minus 1 (i.e., 0xfffffffffffffffe). If the addition would cause the counter's value to exceed the maximum, then the <b><a href="/docs/linux/man/2-write/">write</a></b>(2) either blocks until a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is performed on the file descriptor, or fails with the error <b>EAGAIN</b> if the file descriptor has been made nonblocking.</dd>
<dd>A <b><a href="/docs/linux/man/2-write/">write</a></b>(2) fails with the error <b>EINVAL</b> if the size of the supplied buffer is less than 8 bytes, or if an attempt is made to write the value 0xffffffffffffffff.</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/2-poll/">poll</a></b>(2)</dt> 
 
<dt><b><a href="/docs/linux/man/2-select/">select</a></b>(2)</dt> 
 
<dt>(and similar)</dt> 
<dd>The returned file descriptor supports <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) (and analogously <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)) and <b><a href="/docs/linux/man/2-select/">select</a></b>(2), as follows:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The file descriptor is readable (the <b><a href="/docs/linux/man/2-select/">select</a></b>(2) <i>readfds</i> argument; the <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) <b>POLLIN</b> flag) if the counter has a value greater than 0.</dd> 
<dt>•</dt> 
<dd>The file descriptor is writable (the <b><a href="/docs/linux/man/2-select/">select</a></b>(2) <i>writefds</i> argument; the <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) <b>POLLOUT</b> flag) if it is possible to write a value of at least &quot;1&quot; without blocking.</dd> 
<dt>•</dt> 
<dd>If an overflow of the counter value was detected, then <b><a href="/docs/linux/man/2-select/">select</a></b>(2) indicates the file descriptor as being both readable and writable, and <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) returns a <b>POLLERR</b> event. As noted above, <b><a href="/docs/linux/man/2-write/">write</a></b>(2) can never overflow the counter. However an overflow can occur if 2^64 eventfd &quot;signal posts&quot; were performed by the KAIO subsystem (theoretically possible, but practically unlikely). If an overflow has occurred, then <b><a href="/docs/linux/man/2-read/">read</a></b>(2) will return that maximum <i>uint64_t</i> value (i.e., 0xffffffffffffffff).</dd>
<dd>The eventfd file descriptor also supports the other file-descriptor multiplexing APIs: <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2) and <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2).</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/2-close/">close</a></b>(2)</dt> 
<dd>When the file descriptor is no longer required it should be closed. When all file descriptors associated with the same eventfd object have been closed, the resources for object are freed by the kernel.</dd>
</dl>
<p>A copy of the file descriptor created by <b>eventfd</b>() is inherited by the child produced by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2). The duplicate file descriptor is associated with the same eventfd object. File descriptors created by <b>eventfd</b>() are preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), unless the close-on-exec flag has been set.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>eventfd</b>() returns a new eventfd file descriptor. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An unsupported value was specified in <i>flags</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>Could not mount (internal) anonymous inode device.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to create a new eventfd file descriptor.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>eventfd ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>There are two underlying Linux system calls: <b>eventfd</b>() and the more recent <b>eventfd2</b>(). The former system call does not implement a <i>flags</i> argument. The latter system call implements the <i>flags</i> values described above. The glibc wrapper function will use <b>eventfd2</b>() where it is available.</p> <h3>Additional glibc features</h3>
<p>The GNU C library defines an additional type, and two functions that attempt to abstract some of the details of reading and writing on an eventfd file descriptor:</p>

<pre>typedef uint64_t eventfd_t;
int eventfd_read(int fd, eventfd_t *value);
int eventfd_write(int fd, eventfd_t value);
</pre><p>The functions perform the read and write operations on an eventfd file descriptor, returning 0 if the correct number of bytes was transferred, or -1 otherwise.</p> <h2>STANDARDS</h2>
<p>Linux, GNU.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>eventfd</b>()</dt> 
<dd>Linux 2.6.22, glibc 2.8.</dd> 
<dt><b>eventfd2</b>()</dt> 
<dd>Linux 2.6.27 (see VERSIONS). Since glibc 2.9, the <b>eventfd</b>() wrapper will employ the <b>eventfd2</b>() system call, if it is supported by the kernel.</dd>
</dl> <h2>NOTES</h2>
<p>Applications can use an eventfd file descriptor instead of a pipe (see <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2)) in all cases where a pipe is used simply to signal events. The kernel overhead of an eventfd file descriptor is much lower than that of a pipe, and only one file descriptor is required (versus the two required for a pipe).</p>
<p>When used in the kernel, an eventfd file descriptor can provide a bridge from kernel to user space, allowing, for example, functionalities like KAIO (kernel AIO) to signal to a file descriptor that some operation is complete.</p>
<p>A key point about an eventfd file descriptor is that it can be monitored just like any other file descriptor using <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). This means that an application can simultaneously monitor the readiness of &quot;traditional&quot; files and the readiness of other kernel mechanisms that support the eventfd interface. (Without the <b>eventfd</b>() interface, these mechanisms could not be multiplexed via <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).)</p>
<p>The current value of an eventfd counter can be viewed via the entry for the corresponding file descriptor in the process's <i>/proc/</i>pid<i>/fdinfo</i> directory. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for further details.</p> <h2>EXAMPLES</h2>
<p>The following program creates an eventfd file descriptor and then forks to create a child process. While the parent briefly sleeps, the child writes each of the integers supplied in the program's command-line arguments to the eventfd file descriptor. When the parent has finished sleeping, it reads from the eventfd file descriptor.</p>
<p>The following shell session shows a sample run of the program:</p>

<pre>$<b> ./a.out 1 2 4 7 14</b>
Child writing 1 to efd
Child writing 2 to efd
Child writing 4 to efd
Child writing 7 to efd
Child writing 14 to efd
Child completed write loop
Parent about to read
Parent read 28 (0x1c) from efd
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/eventfd.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int       efd;
    uint64_t  u;
    ssize_t   s;
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s &lt;num&gt;...\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    efd = eventfd(0, 0);
    if (efd == -1)
        err(EXIT_FAILURE, &quot;eventfd&quot;);
    switch (fork()) {
    case 0:
        for (size_t j = 1; j &lt; argc; j++) {
            printf(&quot;Child writing %s to efd\n&quot;, argv[j]);
            u = strtoull(argv[j], NULL, 0);
                    /* strtoull() allows various bases */
            s = write(efd, &amp;u, sizeof(uint64_t));
            if (s != sizeof(uint64_t))
                err(EXIT_FAILURE, &quot;write&quot;);
        }
        printf(&quot;Child completed write loop\n&quot;);
        exit(EXIT_SUCCESS);
    default:
        sleep(2);
        printf(&quot;Parent about to read\n&quot;);
        s = read(efd, &amp;u, sizeof(uint64_t));
        if (s != sizeof(uint64_t))
            err(EXIT_FAILURE, &quot;read&quot;);
        printf(&quot;Parent read %w64u (%#w64x) from efd\n&quot;, u, u);
        exit(EXIT_SUCCESS);
    case -1:
        err(EXIT_FAILURE, &quot;fork&quot;);
    }
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>
