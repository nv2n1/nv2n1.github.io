---
title: "io_uring_sqe_set_buf_group(3)"
name: "io_uring_sqe_set_buf_group"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_sqe_set_buf_group/"
description: "io_uring_sqe_set_buf_group – set buf group for submission queue event"
---

<p>io_uring_sqe_set_buf_group – set buf group for submission queue event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_sqe_set_buf_group(struct io_uring_sqe *sqe,
                                int bgid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_sqe_set_buf_group</b>(3) function sets the associated buf_group of the <i>sqe</i> to <i>bgid</i>.</p>
<p>After the caller has requested a submission queue entry (SQE) with <b>io_uring_get_sqe</b>(3)<b>,</b> they can associate a buf_group with the SQE used for multishot operations.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_cqe_set_data</b>(3)</p>
