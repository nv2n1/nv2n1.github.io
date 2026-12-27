---
title: "io_uring_cq_ready(3)"
name: "io_uring_cq_ready"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cq_ready/"
description: "io_uring_cq_ready – returns number of unconsumed ready entries in the CQ ring"
---

<p>io_uring_cq_ready – returns number of unconsumed ready entries in the CQ ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
unsigned io_uring_cq_ready(const struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cq_ready</b>(3) function returns the number of unconsumed entries that are ready belonging to the <i>ring</i> param.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the number of unconsumed ready entries in the CQ ring.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_wait_cqe</b>(3)</p>
