---
title: "io_uring_sq_ready(3)"
name: "io_uring_sq_ready"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_sq_ready/"
description: "io_uring_sq_ready – number of unconsumed or unsubmitted entries in the SQ ring"
---

<p>io_uring_sq_ready – number of unconsumed or unsubmitted entries in the SQ ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
unsigned io_uring_sq_ready(const struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_sq_ready</b>(3) function returns the number of unconsumed (if SQPOLL) or unsubmitted entries that exist in the SQ ring belonging to the <i>ring</i> param.</p>
<p>Usage of this function only applies if the ring has been setup with <b>IORING_SETUP_SQPOLL,</b> where request submissions, and hence consumption from the SQ ring, happens through a polling thread.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the number of unconsumed or unsubmitted entries in the SQ ring.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_cq_ready</b>(3)</p>
