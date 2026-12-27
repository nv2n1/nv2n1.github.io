---
title: "io_uring_unregister_buf_ring(3)"
name: "io_uring_unregister_buf_ring"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_unregister_buf_ring/"
description: "io_uring_unregister_buf_ring – unregister a previously registered buffer ring"
---

<p>io_uring_unregister_buf_ring – unregister a previously registered buffer ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_unregister_buf_ring(struct io_uring *ring,
                                 int bgid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_unregister_buf_ring</b>(3) function unregisters a previously registered shared buffer ring indicated by <i>bgid</i>.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_unregister_buf_ring</b>(3) returns 0. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_buf_ring_free</b>(3)</p>
