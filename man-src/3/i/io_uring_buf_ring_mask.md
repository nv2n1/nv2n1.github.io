---
title: "io_uring_buf_ring_mask(3)"
name: "io_uring_buf_ring_mask"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_buf_ring_mask/"
description: "io_uring_buf_ring_mask – Calculate buffer ring mask size"
---

<p>io_uring_buf_ring_mask – Calculate buffer ring mask size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_buf_ring_mask(__u32 ring_entries);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_buf_ring_mask</b>(3) calculates the appropriate size mask for a buffer ring. <i>ring_entries</i> is the ring entries as specified in <b>io_uring_register_buf_ring</b>(3)<b>.</b></p>
 <h2>RETURN VALUE</h2>
<p>Size mask for the buffer ring.</p>
 <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_buf_ring_add</b>(3)</p>
