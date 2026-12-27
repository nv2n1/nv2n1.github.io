---
title: "io_uring_prep_read(3)"
name: "io_uring_prep_read"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_read/"
description: "io_uring_prep_read – prepare I/O read request"
---

<p>io_uring_prep_read – prepare I/O read request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_read(struct io_uring_sqe *sqe,
                        int fd,
                        void *buf,
                        unsigned nbytes,
                        __u64 offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_read</b>(3) prepares an IO read request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start reading <i>nbytes</i> into the buffer <i>buf</i> at the specified <i>offset</i>.</p>
<p>On files that support seeking, if the offset is set to <b>-1</b>, the read operation commences at the file offset, and the file offset is incremented by the number of bytes read. See <b><a href="/docs/linux/man/2-read/">read</a></b>(2) for more details. Note that for an async API, reading and updating the current file offset may result in unpredictable behavior, unless access to the file is serialized. It is not encouraged to use this feature, if it's possible to provide the desired IO offset from the application or library.</p>
<p>On files that are not capable of seeking, the offset must be 0 or -1.</p>
<p>After the read has been prepared it can be submitted with one of the submit functions.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>This function accepts an unsigned number of bytes, but io_uring_cqe's result code is an __s32 value, so in theory a short read with a large enough nbytes value could generate an ambiguous return. But the number of bytes actually transferred has the same limit as <b><a href="/docs/linux/man/2-read/">read</a></b>(2) so this cannot happen in practice.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_prep_readv</b>(3), <b>io_uring_prep_readv2</b>(3), <b>io_uring_submit</b>(3)</p>
