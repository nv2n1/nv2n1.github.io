---
title: "io_uring_prep_write_fixed(3)"
name: "io_uring_prep_write_fixed"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_write_fixed/"
description: "io_uring_prep_write_fixed – prepare I/O write request with registered buffer"
---

<p>io_uring_prep_write_fixed – prepare I/O write request with registered buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_write_fixed(struct io_uring_sqe *sqe,
                        int fd,
                        const void *buf,
                        unsigned nbytes,
                        __u64 offset,
                        int buf_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_write_fixed</b>(3) prepares an IO write request with a previously registered IO buffer. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start writing <i>nbytes</i> from the buffer <i>buf</i> at the specified <i>offset</i> and with the buffer matching the registered index of <i>buf_index</i>.</p>
<p>This works just like <b>io_uring_prep_write</b>(3) except it requires the use of buffers that have been registered with <b>io_uring_register_buffers</b>(3). The <i>buf</i> and <i>nbytes</i> arguments must fall within a region specified by <i>buf_index</i> in the previously registered buffer. The buffer need not be aligned with the start of the registered buffer.</p>
<p>After the write has been prepared it can be submitted with one of the submit functions.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>Despite accepting an unsigned number of bytes, this function can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_prep_write</b>(3), <b>io_uring_register_buffers</b>(3)</p>
