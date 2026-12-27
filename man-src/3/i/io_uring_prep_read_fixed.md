---
title: "io_uring_prep_read_fixed(3)"
name: "io_uring_prep_read_fixed"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_read_fixed/"
description: "io_uring_prep_read_fixed – prepare I/O read request with registered buffer"
---

<p>io_uring_prep_read_fixed – prepare I/O read request with registered buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_read_fixed(struct io_uring_sqe *sqe,
                        int fd,
                        void *buf,
                        unsigned nbytes,
                        __u64 offset,
                        int buf_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_read_fixed</b>(3) prepares an IO read request with a previously registered IO buffer. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start reading <i>nbytes</i> into the buffer <i>buf</i> at the specified <i>offset</i>, and with the buffer matching the registered index of <i>buf_index</i>.</p>
<p>This works just like <b>io_uring_prep_read</b>(3) except it requires the use of buffers that have been registered with <b>io_uring_register_buffers</b>(3). The <i>buf</i> and <i>nbytes</i> arguments must fall within a region specified by <i>buf_index</i> in the previously registered buffer. The buffer need not be aligned with the start of the registered buffer.</p>
<p>After the read has been prepared it can be submitted with one of the submit functions.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>This function accepts an unsigned number of bytes, but io_uring_cqe's result code is an __s32 value, so in theory a short read with a large enough nbytes value could generate an ambiguous return. But the number of bytes actually transferred has the same limit as <b><a href="/docs/linux/man/2-read/">read</a></b>(2) so this cannot happen in practice.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_prep_read</b>(3), <b>io_uring_register_buffers</b>(3)</p>
