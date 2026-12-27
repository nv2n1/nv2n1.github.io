---
title: "io_uring_get_sqe128(3)"
name: "io_uring_get_sqe128"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_get_sqe128/"
description: "io_uring_get_sqe128 – get the next available 128-byte submission queue entry from the submission queue"
---

<p>io_uring_get_sqe128 – get the next available 128-byte submission queue entry from the submission queue</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
struct io_uring_sqe *io_uring_get_sqe128(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_get_sqe128</b>(3) function gets the next available 128-byte submission queue entry from the submission queue belonging to the <i>ring</i> param.</p>
<p>On success <b>io_uring_get_sqe128</b>(3) returns a pointer to the submission queue entry. On failure <b>NULL</b> is returned.</p>
<p>If a submission queue entry is returned, it should be filled out via one of the prep functions such as <b>io_uring_prep_uring_cmd128</b>(3) and submitted via <b>io_uring_submit</b>(3).</p>
<p>Note that neither <b>io_uring_get_sqe128</b>(3) nor the prep functions set (or clear) the <b>user_data</b> field of the SQE. If the caller expects <b>io_uring_cqe_get_data</b>(3) or <b>io_uring_cqe_get_data64</b>(3) to return valid data when reaping IO completions, either <b>io_uring_sqe_set_data</b>(3) or <b>io_uring_sqe_set_data64</b>(3) <b>MUST</b> have been called before submitting the request.</p>
 <h2>RETURN VALUE</h2>
<p><b>io_uring_get_sqe128</b>(3) returns a pointer to the next submission queue event on success and NULL on failure. If <b>NULL</b> is returned, the SQ ring either wasn't created with support for 128-byte SQE entries ( <b>IORING_SETUP_SQE128</b> or <b>IORING_SETUP_SQE_MIXED</b> ) or is currently full and entries must be submitted for processing before new ones can get allocated.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_sqe_set_data</b>(3)</p>
