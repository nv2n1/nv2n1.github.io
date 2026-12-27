---
title: "io_uring_sqe_set_data64(3)"
name: "io_uring_sqe_set_data64"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_sqe_set_data64/"
description: "io_uring_sqe_set_data – set user data for submission queue event"
---

<p>io_uring_sqe_set_data – set user data for submission queue event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_sqe_set_data(struct io_uring_sqe *sqe,
                           void *user_data);
void io_uring_sqe_set_data64(struct io_uring_sqe *sqe,
                             __u64 data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_sqe_set_data</b>(3) function stores a <i>user_data</i> pointer with the submission queue entry <i>sqe</i>.</p>
<p>The <b>io_uring_sqe_set_data64</b>(3) function stores a 64-bit <i>data</i> value with the submission queue entry <i>sqe</i>.</p>
<p>After the caller has requested a submission queue entry (SQE) with <b>io_uring_get_sqe</b>(3)<b>,</b> they can associate a data pointer or value with the SQE. Once the completion arrives, the function <b>io_uring_cqe_get_data</b>(3) or <b>io_uring_cqe_get_data64</b>(3) can be called to retrieve the data pointer or value associated with the submitted request.</p>
<p>Note that if neither of these functions are called, or the <i>user_data</i> field in the <i>sqe</i> isn't set manually either, then the field may contain a value from a previous use of this sqe. If an application relies on always having a valid <i>user_data</i> value present, it must always assign one to each sqe.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_cqe_get_data</b>(3)</p>
