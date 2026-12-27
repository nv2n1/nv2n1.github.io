---
title: "io_uring_buf_ring_add(3)"
name: "io_uring_buf_ring_add"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_buf_ring_add/"
description: "io_uring_buf_ring_add – add buffers to a shared buffer ring"
---

<p>io_uring_buf_ring_add – add buffers to a shared buffer ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_buf_ring_add(struct io_uring_buf_ring *br,
                           void *addr,
                           unsigned int len,
                           unsigned short bid,
                           int mask,
                           int buf_offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_buf_ring_add</b>(3) adds a new buffer to the shared buffer ring <i>br</i>. The buffer address is indicated by <i>addr</i> and is of <i>len</i> bytes of length. <i>bid</i> is the buffer ID, which will be returned in the CQE. <i>mask</i> is the size mask of the ring, available from <b>io_uring_buf_ring_mask</b>(3)<b>.</b> <i>buf_offset</i> is the offset to insert at from the current tail. If just one buffer is provided before the ring tail is committed with <b>io_uring_buf_ring_advance</b>(3) or <b>io_uring_buf_ring_cq_advance</b>(3), then <i>buf_offset</i> should be 0. If buffers are provided in a loop before being committed, the <i>buf_offset</i> must be incremented by one for each buffer added.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>NOTES</h2>
<p>liburing (or the kernel, for that matter) doesn't care about what buffer ID maps to what buffer, and in fact when recycling buffers after use, the application is free to add a different buffer into the same buffer ID location. All that matters is that the application knows what a given buffer ID in time corresponds to in terms of virtual memory. There's no liburing or kernel assumption that these mappings are persistent over time, they can very well be different every time a given buffer ID is added to the provided buffer ring.</p>
<p>Note that no uring functions can write more than INT_MAX bytes to a buffer in a single call. For details, see the man pages for individual functions.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_buf_ring_mask</b>(3), <b>io_uring_buf_ring_advance</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3)</p>
