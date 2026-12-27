---
title: "io_uring_buf_ring_available(3)"
name: "io_uring_buf_ring_available"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_buf_ring_available/"
description: "io_uring_buf_ring_available – return number of unconsumed provided ring buffer entries"
---

<p>io_uring_buf_ring_available – return number of unconsumed provided ring buffer entries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_buf_ring_available(struct io_uring *ring,
                                struct io_uring_buf_ring *br,
                                unsigned short bgid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_buf_ring_available</b>(3) helper returns the number of unconsumed (by the kernel) entries in the <i>br</i> provided buffer group belonging to the io_uring <i>ring</i> and identified by the buffer group ID <i>bgid.</i></p>
<p>Since the head of the provided buffer ring is only visible to the kernel, it's impossible to otherwise know how many unconsumed entries exist in the given provided buffer ring. This function query the kernel to return that number. Available since kernel 6.8.</p>
 <h2>NOTES</h2>
<p>The returned number of entries reflect the amount of unconsumed entries at the time that it was queried. If inflight IO exists that may consume provided buffers from this buffer group, then the returned value is inherently racy.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of unconsumed entries on success, which may be 0. In case of error, may return <b>-ENOENT</b> if the specified buffer group doesn't exist, or <b>-EINVAL</b> if the buffer group isn't of the correct type, or if the kernel doesn't support this feature.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_buf_ring_add</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3)</p>
