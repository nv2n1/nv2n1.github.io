---
title: "io_uring_prep_fsync(3)"
name: "io_uring_prep_fsync"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_fsync/"
description: "io_uring_prep_fsync – prepare an fsync request"
---

<p>io_uring_prep_fsync – prepare an fsync request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_fsync(struct io_uring_sqe *sqe,
                         int fd,
                         unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_fsync</b>(3) function prepares an fsync request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> that should get synced, with the modifier flags indicated by the <i>flags</i> argument.</p>
<p>This function prepares an fsync request. It can act either like an <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) operation, which is the default behavior. If <b>IORING_FSYNC_DATASYNC</b> is set in the <i>flags</i> argument, then it behaves like <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2). If no range is specified, the <i>fd</i> will be synced from 0 to end-of-file.</p>
<p>It's possible to specify a range to sync, if one is desired. If the <i>off</i> field of the SQE is set to non-zero, then that indicates the offset to start syncing at. If <i>len</i> is set in the SQE, then that indicates the size in bytes to sync from the offset. Note that these fields are not accepted by this helper, so they have to be set manually in the SQE after calling this prep helper.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2)</p>
