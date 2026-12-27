---
title: "io_uring_get_sqe(3)"
name: "io_uring_get_sqe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_get_sqe/"
description: "io_uring_get_sqe – get the next available submission queue entry from the submission queue"
---

<p>io_uring_get_sqe – get the next available submission queue entry from the submission queue</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
struct io_uring_sqe *io_uring_get_sqe(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_get_sqe</b>(3) function gets the next available submission queue entry from the submission queue belonging to the <i>ring</i> param.</p>
<p>On success <b>io_uring_get_sqe</b>(3) returns a pointer to the submission queue entry. On failure NULL is returned.</p>
<p>If a submission queue entry is returned, it should be filled out via one of the prep functions such as <b>io_uring_prep_read</b>(3) and submitted via <b>io_uring_submit</b>(3).</p>
<p>Note that neither <b>io_uring_get_sqe</b> nor the prep functions set (or clear) the <b>user_data</b> field of the SQE. If the caller expects <b>io_uring_cqe_get_data</b>(3) or <b>io_uring_cqe_get_data64</b>(3) to return valid data when reaping IO completions, either <b>io_uring_sqe_set_data</b>(3) or <b>io_uring_sqe_set_data64</b>(3) <b>MUST</b> have been called before submitting the request.</p>
 <h2>RETURN VALUE</h2>
<p><b>io_uring_get_sqe</b>(3) returns a pointer to the next submission queue event on success and NULL on failure. If NULL is returned, the SQ ring is currently full and entries must be submitted for processing before new ones can get allocated.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_sqe_set_data</b>(3)</p>
