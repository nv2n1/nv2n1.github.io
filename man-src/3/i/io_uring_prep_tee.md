---
title: "io_uring_prep_tee(3)"
name: "io_uring_prep_tee"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_tee/"
description: "io_uring_prep_tee – prepare a tee request"
---

<p>io_uring_prep_tee – prepare a tee request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_tee(struct io_uring_sqe *sqe,
                       int fd_in,
                       int fd_out,
                       unsigned int nbytes,
                       unsigned int splice_flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_tee</b>(3) function prepares a tee request. The submission queue entry <i>sqe</i> is setup to use as input the file descriptor <i>fd_in</i> and as output the file descriptor <i>fd_out</i> duplicating up to <i>nbytes</i> bytes worth of data. <i>splice_flags</i> are modifier flags for the operation. See <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2) for the generic splice flags.</p>
<p>If <i>fd_out</i> is a direct descriptor, <b>IOSQE_FIXED_FILE</b> can be set in the SQE to indicate that. For the input file, the io_uring specific <b>SPLICE_F_FD_IN_FIXED</b> can be set and <i>fd_in</i> given as a registered file descriptor offset.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>Despite accepting an unsigned number of bytes, this function can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface). In practice, limits as low as 65536 have been observed (just like with <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2) itself).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2)</p>
