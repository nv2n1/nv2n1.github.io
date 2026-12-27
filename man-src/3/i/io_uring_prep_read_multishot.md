---
title: "io_uring_prep_read_multishot(3)"
name: "io_uring_prep_read_multishot"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_read_multishot/"
description: "io_uring_prep_read_multishot – prepare I/O read multishot request"
---

<p>io_uring_prep_read_multishot – prepare I/O read multishot request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_read_multishot(struct io_uring_sqe *sqe,
                                  int fd,
                                  unsigned nbytes,
                                  __u64 offset,
                                  int buf_group);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_read_multishot</b>(3) helper prepares an IO read multishot request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start reading into a buffer from the provided buffer group with ID <i>buf_group</i> at the specified <i>offset</i>.</p>
<p><i>nbytes</i> must be set to zero, as the size read will be given by the size of the buffers in the indicated buffer group IO.</p>
<p>On files that are not capable of seeking, the offset must be 0 or -1.</p>
<p>If <i>nbytes</i> exceeds the size of the buffers in the specified buffer group, or if <i>nbytes</i> is <b>0 ,</b> then the size of the buffer in that group will be used for the transfer.</p>
<p>A multishot read request will repeatedly trigger a completion event whenever data is available to read from the file. Because of that, this type of request can only be used with a file type that is pollable. Examples of that include pipes, tun devices, etc. If used with a regular file, or a wrong file type in general, the request will fail with <b>-EBADFD</b> in the CQE <i>res</i> field.</p>
<p>Since multishot requests repeatedly trigger completion events as data arrives, it must be used with provided buffers. With provided buffers, the application provides buffers to io_uring upfront, and then the kernel picks a buffer from the specified group in <i>buf_group</i> when the request is ready to transfer data.</p>
<p>A multishot request will persist as long as no errors are encountered doing handling of the request. For each CQE posted on behalf of this request, the CQE <i>flags</i> will have <b>IORING_CQE_F_MORE</b> set if the application should expect more completions from this request. If this flag isn't set, then that signifies termination of the multishot read request.</p>
<p>After the read has been prepared it can be submitted with one of the submit functions.</p>
<p>Available since 6.7.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p>
<p>This function accepts an unsigned number of bytes, but io_uring_cqe's result code is an __s32 value, so in theory a short read with a large enough nbytes value could generate an ambiguous return. But the number of bytes actually transferred has the same limit as <b><a href="/docs/linux/man/2-read/">read</a></b>(2) so this cannot happen in practice.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_prep_read</b>(3), <b>io_uring_buf_ring_init</b>(3) <b>io_uring_buf_ring_add</b>(3), <b>io_uring_submit</b>(3)</p>
