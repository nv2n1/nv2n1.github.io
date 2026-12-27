---
title: "io_uring_get_events(3)"
name: "io_uring_get_events"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_get_events/"
description: "io_uring_get_events – Flush outstanding requests to CQE ring"
---

<p>io_uring_get_events – Flush outstanding requests to CQE ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_get_events(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_get_events</b>(3) function runs outstanding work and flushes completion events to the CQE ring.</p>
<p>There can be events needing to be flushed if the ring was full and had overflowed. Alternatively if the ring was setup with the <b>IORING_SETUP_DEFER_TASKRUN</b> flag then this will process outstanding tasks, possibly resulting in more CQEs.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_get_events</b>(3) returns 0. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit_and_get_events</b>(3), <b>io_uring_cq_has_overflow</b>(3)</p>
