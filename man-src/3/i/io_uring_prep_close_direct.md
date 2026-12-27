---
title: "io_uring_prep_close_direct(3)"
name: "io_uring_prep_close_direct"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_close_direct/"
description: "io_uring_prep_close – prepare a file descriptor close request"
---

<p>io_uring_prep_close – prepare a file descriptor close request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_close(struct io_uring_sqe *sqe,
                          int fd);
void io_uring_prep_close_direct(struct io_uring_sqe *sqe,
                                unsigned file_index);
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_close</b>(3) function prepares a close request. The submission queue entry <i>sqe</i> is setup to close the file descriptor indicated by <i>fd</i>.</p>
<p>For a direct descriptor close request, the offset is specified by the <i>file_index</i> argument instead of the <i>fd</i>. This is identical to unregistering the direct descriptor, and is provided as a convenience. Note that even though it's closing a direct descriptor, the application must not set <b>IOSQE_FIXED_FILE</b> on the SQE. Otherwise the request will complete with <b>-EBADF</b> as the result.</p>
<p>These functions prepare an async <b><a href="/docs/linux/man/2-close/">close</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. For closing of a direct descriptor, the only failure cases are the kernel running completely out of memory, or if the application has specified an invalid direct descriptor. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-close/">close</a></b>(2)</p>
