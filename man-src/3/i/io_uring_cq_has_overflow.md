---
title: "io_uring_cq_has_overflow(3)"
name: "io_uring_cq_has_overflow"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cq_has_overflow/"
description: "io_uring_cq_has_overflow – returns if there are overflow entries waiting to move to the CQ ring"
---

<p>io_uring_cq_has_overflow – returns if there are overflow entries waiting to move to the CQ ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
bool io_uring_cq_has_overflow(const struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cq_has_overflow</b>(3) function informs the application if CQ entries have overflowed and are waiting to be flushed to the CQ ring. For example using <b>io_uring_get_events</b>(3)</p> <h2>NOTES</h2>
<p>Using this function is only valid if the ring has <b>IORING_FEAT_NODROP</b> set, as it's checking for a flag set by kernels supporting that feature. For really old kernels that don't support this feature, if CQE overflow is experienced the CQEs are lost. If that happens, the CQ ring overflow offset will get incremented.</p> <h2>RETURN VALUE</h2>
<p>True if there are CQ entries waiting to be flushed to the CQ ring.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_events</b>(3)</p>
