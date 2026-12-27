---
title: "io_uring_cqe_get_data64(3)"
name: "io_uring_cqe_get_data64"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cqe_get_data64/"
description: "io_uring_cqe_get_data – get user data for completion event"
---

<p>io_uring_cqe_get_data – get user data for completion event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void *io_uring_cqe_get_data(struct io_uring_cqe *cqe);
__u64 io_uring_cqe_get_data64(struct io_uring_cqe *cqe);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cqe_get_data</b>(3) function returns the user_data with the completion queue entry <i>cqe</i> as a data pointer.</p>
<p>The <b>io_uring_cqe_get_data64</b>(3) function returns the user_data with the completion queue entry <i>cqe</i> as a 64-bit data value.</p>
<p>After the caller has received a completion queue entry (CQE) with <b>io_uring_wait_cqe</b>(3), the application can call <b>io_uring_cqe_get_data</b>(3) or <b>io_uring_cqe_get_data64</b>(3) function to retrieve the <i>user_data</i> value. This requires that <i>user_data</i> has been set earlier with the function <b>io_uring_sqe_set_data</b>(3) or <b>io_uring_sqe_set_data64</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>If the <i>user_data</i> value has been set before submitting the request, it will be returned. Otherwise, the return value is undefined.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_sqe_set_data</b>(3), <b>io_uring_sqe_submit</b>(3)</p>
