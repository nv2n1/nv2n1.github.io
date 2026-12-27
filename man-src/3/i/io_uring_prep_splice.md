---
title: "io_uring_prep_splice(3)"
name: "io_uring_prep_splice"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_splice/"
description: "io_uring_prep_splice – prepare an splice request"
---

<p>io_uring_prep_splice – prepare an splice request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_splice(struct io_uring_sqe *sqe,
                          int fd_in,
                          int64_t off_in,
                          int fd_out,
                          int64_t off_out,
                          unsigned int nbytes,
                          unsigned int splice_flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_splice</b>(3) function prepares a splice request. The submission queue entry <i>sqe</i> is setup to use as input the file descriptor <i>fd_in</i> at offset <i>off_in</i>, splicing data to the file descriptor at <i>fd_out</i> and at offset <i>off_out</i>. <i>nbytes</i> bytes of data should be spliced between the two descriptors. <i>splice_flags</i> are modifier flags for the operation. See <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) for the generic splice flags.</p>
<p>If <i>fd_out</i> is a direct descriptor, <b>IOSQE_FIXED_FILE</b> can be set in the SQE to indicate that. For the input file, the io_uring specific <b>SPLICE_F_FD_IN_FIXED</b> can be set in <i>splice_flags</i> and <i>fd_in</i> given as a registered file descriptor offset.</p>
<p>If <i>fd_in</i> refers to a pipe, <i>off_in</i> is ignored and must be set to -1.</p>
<p>If <i>fd_in</i> does not refer to a pipe and <i>off_in</i> is -1, then <i>nbytes</i> are read from <i>fd_in</i> starting from the file offset, which is incremented by the number of bytes read.</p>
<p>If <i>fd_in</i> does not refer to a pipe and <i>off_in</i> is not -1, then the starting offset of <i>fd_in</i> will be <i>off_in</i>.</p>
<p>The same rules apply to <i>fd_out</i> and <i>off_out</i>.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2)</p>
 <h2>NOTES</h2>
<p>Note that even if <i>fd_in</i> or <i>fd_out</i> refers to a pipe, the splice operation can still fail with <b>EINVAL</b> if one of the fd doesn't explicitly support splice operation, e.g. reading from terminal is unsupported from kernel 5.7 to 5.11.</p>
<p>Despite accepting an unsigned number of bytes, this function can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface). In practice, limits as low as 65536 have been observed (just like with <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) itself).</p>
