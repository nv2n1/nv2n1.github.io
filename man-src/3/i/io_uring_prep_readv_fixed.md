---
title: "io_uring_prep_readv_fixed(3)"
name: "io_uring_prep_readv_fixed"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_readv_fixed/"
description: "io_uring_prep_readv_fixed – prepare a vectored read using fixed buffers"
---

<p>io_uring_prep_readv_fixed – prepare a vectored read using fixed buffers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_readv_fixed(struct io_uring_sqe *sqe,
                               int fd,
                               const struct iovec *iovecs,
                               unsigned nr_vecs,
                               __u64 offset,
                               int flags,
                               int buf_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_readv_fixed</b>(3) function prepares a vectored read request using fixed (registered) buffers. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start reading <i>nr_vecs</i> iovecs from the file position <i>offset</i>.</p>
<p>The <i>iovecs</i> argument points to an array of iovec structures describing the read buffers. All buffers must be part of the registered buffer set at index <i>buf_index</i>, previously registered with <b>io_uring_register_buffers</b>(3).</p>
<p>The <i>flags</i> argument can contain any per-request flags, such as <b>RWF_NOWAIT</b> or other flags supported by <b><a href="/docs/linux/man/2-preadv2/">preadv2</a></b>(2).</p>
<p>Using fixed buffers avoids the overhead of mapping buffers for each I/O operation, improving performance for applications that reuse the same buffers.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation, the number of bytes read on success. On error, a negative errno value is returned.</p> <h2>NOTES</h2>
<p>This function accepts an array of iovec's with a size_t number of bytes each, but io_uring_cqe's result code is an __s32 value, so in theory a short read with a large enough iov_len value could generate an ambiguous return. But the number of bytes actually transferred has the same limit as <b><a href="/docs/linux/man/2-read/">read</a></b>(2) so this cannot happen in practice.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_readv</b>(3), <b>io_uring_prep_readv2</b>(3), <b>io_uring_prep_read_fixed</b>(3), <b>io_uring_prep_writev_fixed</b>(3), <b>io_uring_register_buffers</b>(3)</p>
