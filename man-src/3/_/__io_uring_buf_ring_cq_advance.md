---
title: "__io_uring_buf_ring_cq_advance(3)"
name: "__io_uring_buf_ring_cq_advance"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__io_uring_buf_ring_cq_advance/"
description: "io_uring_buf_ring_cq_advance – advance index of provided buffer and CQ ring"
---

<p>io_uring_buf_ring_cq_advance – advance index of provided buffer and CQ ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_buf_ring_cq_advance(struct io_uring *ring,
                                  struct io_uring_buf_ring *br,
                                  int count);
void __io_uring_buf_ring_cq_advance(struct io_uring *ring,
                                    struct io_uring_buf_ring *br,
                                    int cq_count,
                                    int buf_count);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_buf_ring_cq_advance</b>(3) commits <i>count</i> previously added buffers to the shared buffer ring <i>br</i>, making them visible to the kernel and hence consumable. This passes ownership of the buffer to the ring. At the same time, it advances the CQ ring of <i>ring</i> by <i>count</i> amount. This effectively bundles both a <b>io_uring_buf_ring_advance</b>(3) call and a <b>io_uring_cq_advance</b>(3) into one operation. Since updating either ring index entails a store memory barrier, doing both at once is more efficient.</p>
<p>The <b>__io_uring_buf_ring_cq_advance</b>(3) function performs the same operation, except it splits the counts into two separate values. It advances the CQ ring by <i>cq_count</i> entries, and the buffer ring by <i>buf_count</i> entries rather than increment both by the same value.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_buf_ring_add</b>(3), <b>io_uring_buf_ring_advance</b>(3)</p>
