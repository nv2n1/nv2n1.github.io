---

title: "tee(2)"
name: "tee"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tee/"
description: "tee – duplicating pipe content"
---

<p>tee – duplicating pipe content</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;
ssize_t tee(int fd_in, int fd_out, size_t size, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>tee</b>() duplicates up to <i>size</i> bytes of data from the pipe referred to by the file descriptor <i>fd_in</i> to the pipe referred to by the file descriptor <i>fd_out</i>. It does not consume the data that is duplicated from <i>fd_in</i>; therefore, that data can be copied by a subsequent <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2).</p>
<p><i>flags</i> is a bit mask that is composed by ORing together zero or more of the following values:</p>
<dl> 
<dt><b>SPLICE_F_MOVE</b></dt> 
<dd>Currently has no effect for <b>tee</b>(); see <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2).</dd> 
<dt><b>SPLICE_F_NONBLOCK</b></dt> 
<dd>Do not block on I/O; see <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) for further details.</dd> 
<dt><b>SPLICE_F_MORE</b></dt> 
<dd>Currently has no effect for <b>tee</b>(), but may be implemented in the future; see <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2).</dd> 
<dt><b>SPLICE_F_GIFT</b></dt> 
<dd>Unused for <b>tee</b>(); see <b><a href="/docs/linux/man/2-vmsplice/">vmsplice</a></b>(2).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>tee</b>() returns the number of bytes that were duplicated between the input and output. A return value of 0 means that there was no data to transfer, and it would not make sense to block, because there are no writers connected to the write end of the pipe referred to by <i>fd_in</i>.</p>
<p>On error, <b>tee</b>() returns -1 and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd><b>SPLICE_F_NONBLOCK</b> was specified in <i>flags</i> or one of the file descriptors had been marked as nonblocking (<b>O_NONBLOCK</b>)<b>,</b> and the operation would block.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd_in</i> or <i>fd_out</i> does not refer to a pipe; or <i>fd_in</i> and <i>fd_out</i> refer to the same pipe.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.17, glibc 2.5.</p> <h2>NOTES</h2>
<p>Conceptually, <b>tee</b>() copies the data between the two pipes. In reality no real data copying takes place though: under the covers, <b>tee</b>() assigns data to the output by merely grabbing a reference to the input.</p> <h2>EXAMPLES</h2>
<p>The example below implements a basic <b><a href="/docs/linux/man/1-tee/">tee</a></b>(1) program using the <b>tee</b>() system call. Here is an example of its use:</p>

<pre>$<b> date | ./a.out out.log | cat</b>;
Tue Oct 28 10:06:00 CET 2014
$<b> cat out.log</b>;
Tue Oct 28 10:06:00 CET 2014
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;errno.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;limits.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int      fd;
    ssize_t  size, ssize;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;file&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    fd = open(argv[1], O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (fd == -1) {
        perror(&quot;open&quot;);
        exit(EXIT_FAILURE);
    }
    for (;;) {
        /*
         * tee stdin to stdout.
         */
        size = tee(STDIN_FILENO, STDOUT_FILENO,
                  INT_MAX, SPLICE_F_NONBLOCK);
        if (size &lt; 0) {
            if (errno == EAGAIN)
                continue;
            perror(&quot;tee&quot;);
            exit(EXIT_FAILURE);
        }
        if (size == 0)
            break;
        /*
         * Consume stdin by splicing it to a file.
         */
        while (size &gt; 0) {
            ssize = splice(STDIN_FILENO, NULL, fd, NULL,
                          size, SPLICE_F_MOVE);
            if (ssize &lt; 0) {
                perror(&quot;splice&quot;);
                exit(EXIT_FAILURE);
            }
            size -= ssize;
        }
    }
    close(fd);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), <b><a href="/docs/linux/man/2-vmsplice/">vmsplice</a></b>(2), <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)</p>
