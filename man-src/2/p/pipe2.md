---

title: "pipe2(2)"
name: "pipe2"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pipe2/"
description: "pipe, pipe2 – create pipe"
---

<p>pipe, pipe2 – create pipe</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int pipe(int pipefd[2]);
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;              /* Definition of O_* constants */
#include &lt;unistd.h&gt;
int pipe2(int pipefd[2], int flags);
/* On Alpha, IA-64, MIPS, SuperH, and SPARC/SPARC64, pipe() has the
   following prototype; see VERSIONS */
#include &lt;unistd.h&gt;
struct fd_pair {
    long fd[2];
};
struct fd_pair pipe(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>pipe</b>() creates a pipe, a unidirectional data channel that can be used for interprocess communication. The array <i>pipefd</i> is used to return two file descriptors referring to the ends of the pipe. <i>pipefd[0]</i> refers to the read end of the pipe. <i>pipefd[1]</i> refers to the write end of the pipe. Data written to the write end of the pipe is buffered by the kernel until it is read from the read end of the pipe. For further details, see <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7).</p>
<p>If <i>flags</i> is 0, then <b>pipe2</b>() is the same as <b>pipe</b>(). The following values can be bitwise ORed in <i>flags</i> to obtain different behavior:</p>
<dl> 
<dt><b>O_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the two new file descriptors. See the description of the same flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd> 
<dt><b>O_DIRECT</b> (since Linux 3.4)</dt> 
<dd>Create a pipe that performs I/O in &quot;packet&quot; mode. Each <b><a href="/docs/linux/man/2-write/">write</a></b>(2) to the pipe is dealt with as a separate packet, and <b><a href="/docs/linux/man/2-read/">read</a></b>(2)s from the pipe will read one packet at a time. Note the following points:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Writes of greater than <b>PIPE_BUF</b> bytes (see <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)) will be split into multiple packets. The constant <b>PIPE_BUF</b> is defined in <i>&lt;limits.h&gt;</i>.</dd> 
<dt>•</dt> 
<dd>If a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) specifies a buffer size that is smaller than the next packet, then the requested number of bytes are read, and the excess bytes in the packet are discarded. Specifying a buffer size of <b>PIPE_BUF</b> will be sufficient to read the largest possible packets (see the previous point).</dd> 
<dt>•</dt> 
<dd>Zero-length packets are not supported. (A <b><a href="/docs/linux/man/2-read/">read</a></b>(2) that specifies a buffer size of zero is a no-op, and returns 0.)</dd>
<dd>Older kernels that do not support this flag will indicate this via an <b>EINVAL</b> error.</dd> 
 
<dd>Since Linux 4.5, it is possible to change the <b>O_DIRECT</b> setting of a pipe file descriptor using <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</dd></dl>
<dl> 
<dt><b>O_NONBLOCK</b></dt> 
<dd>Set the <b>O_NONBLOCK</b> file status flag on the open file descriptions referred to by the new file descriptors. Using this flag saves extra calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) to achieve the same result.</dd> 
<dt><b>O_NOTIFICATION_PIPE</b></dt> 
<dd>Since Linux 5.8, general notification mechanism is built on the top of the pipe where kernel splices notification messages into pipes opened by user space. The owner of the pipe has to tell the kernel which sources of events to watch and filters can also be applied to select which subevents should be placed into the pipe.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, <i>errno</i> is set to indicate the error, and <i>pipefd</i> is left unchanged.</p>
<p>On Linux (and other systems), <b>pipe</b>() does not modify <i>pipefd</i> on failure. A requirement standardizing this behavior was added in POSIX.1-2008 TC2. The Linux-specific <b>pipe2</b>() system call likewise does not modify <i>pipefd</i> on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>pipefd</i> is not valid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pipe2</b>()) Invalid value in <i>flags</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The user hard limit on memory that can be allocated for pipes has been reached and the caller is not privileged; see <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7).</dd> 
<dt><b>ENOPKG</b></dt> 
<dd>(<b>pipe2</b>()) <b>O_NOTIFICATION_PIPE</b> was passed in <i>flags</i> and support for notifications (<b>CONFIG_WATCH_QUEUE</b>) is not compiled into the kernel.</dd>
</dl> <h2>VERSIONS</h2>
<p>The System V ABI on some architectures allows the use of more than one register for returning multiple values; several architectures (namely, Alpha, IA-64, MIPS, SuperH, and SPARC/SPARC64) (ab)use this feature in order to implement the <b>pipe</b>() system call in a functional manner: the call doesn't take any arguments and returns a pair of file descriptors as the return value on success. The glibc <b>pipe</b>() wrapper function transparently deals with this. See <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2) for information regarding registers used for storing second file descriptor.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>pipe</b>()</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>pipe2</b>()</dt> 
<dd>POSIX.1-2024. Linux 2.6.27, glibc 2.9.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following program creates a pipe, and then <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)s to create a child process; the child inherits a duplicate set of file descriptors that refer to the same pipe. After the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), each process closes the file descriptors that it doesn't need for the pipe (see <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)). The parent then writes the string contained in the program's command-line argument to the pipe, and the child reads this string a byte at a time from the pipe and echoes it on standard output.</p> <h3>Program source</h3>
<pre>#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int    pipefd[2];
    char   buf;
    pid_t  cpid;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;string&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    if (pipe(pipefd) == -1)
        err(EXIT_FAILURE, &quot;pipe&quot;);
    cpid = fork();
    if (cpid == -1)
        err(EXIT_FAILURE, &quot;fork&quot;);
    if (cpid == 0) {    /* Child reads from pipe */
        if (close(pipefd[1]) == -1)  /* Close unused write end */
            err(EXIT_FAILURE, &quot;close&quot;);
        while (read(pipefd[0], &amp;buf, 1) &gt; 0) {
            if (write(STDOUT_FILENO, &amp;buf, 1) != 1)
                err(EXIT_FAILURE, &quot;write&quot;);
        }
        if (write(STDOUT_FILENO, &quot;\n&quot;, 1) != 1)
            err(EXIT_FAILURE, &quot;write&quot;);
        if (close(pipefd[0]) == -1)
            err(EXIT_FAILURE, &quot;close&quot;);
        _exit(EXIT_SUCCESS);
    } else {            /* Parent writes argv[1] to pipe */
        if (close(pipefd[0]) == -1)  /* Close unused read end */
            err(EXIT_FAILURE, &quot;close&quot;);
        if (write(pipefd[1], argv[1], strlen(argv[1])) != strlen(argv[1]))
            err(EXIT_FAILURE, &quot;write&quot;);
        if (close(pipefd[1]) == -1)  /* Reader will see EOF */
            err(EXIT_FAILURE, &quot;close&quot;);
        if (wait(NULL) == -1)        /* Wait for child */
            err(EXIT_FAILURE, &quot;wait&quot;);
        exit(EXIT_SUCCESS);
    }
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2), <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2), <b><a href="/docs/linux/man/2-vmsplice/">vmsplice</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3), <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)</p>
