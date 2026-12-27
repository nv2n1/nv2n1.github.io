---
title: "io_uring_cqe_nr(3)"
name: "io_uring_cqe_nr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cqe_nr/"
description: "io_uring_cqe_nr – return the number of CQ ring slots consumed by a CQE"
---

<p>io_uring_cqe_nr – return the number of CQ ring slots consumed by a CQE</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
unsigned io_uring_cqe_nr(const struct io_uring_cqe *cqe);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cqe_nr</b>(3) function returns the number of CQ ring slots consumed by <i>cqe</i>. For normal 16-byte CQEs, this returns 1. For 32-byte CQEs (when <b>IORING_CQE_F_32</b> is set in the CQE flags), this returns 2.</p>
<p>This function is useful when advancing the CQ ring with <b>io_uring_cq_advance</b>(3) on rings that use <b>IORING_SETUP_CQE_MIXED</b> where both 16-byte and 32-byte CQEs may be present.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 1 for normal CQEs, or 2 for 32-byte CQEs.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_cq_advance</b>(3), <b>io_uring_cqe_seen</b>(3), <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)</p>
