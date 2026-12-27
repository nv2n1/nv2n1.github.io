---
title: "io_uring_buf_ring_advance(3)"
name: "io_uring_buf_ring_advance"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_buf_ring_advance/"
description: "io_uring_buf_ring_advance – advance index of provided buffer in buffer ring"
---

<p>io_uring_buf_ring_advance – advance index of provided buffer in buffer ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_buf_ring_advance(struct io_uring_buf_ring *br,
                               int count);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_buf_ring_advance</b>(3) commits <i>count</i> previously added buffers to the shared buffer ring <i>br</i>, making them visible to the kernel and hence consumable. This passes ownership of the buffer to the ring.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_buf_ring_add</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3)</p>
