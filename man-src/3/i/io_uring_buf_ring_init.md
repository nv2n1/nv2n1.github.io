---
title: "io_uring_buf_ring_init(3)"
name: "io_uring_buf_ring_init"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_buf_ring_init/"
description: "io_uring_buf_ring_init – Initialise a buffer ring"
---

<p>io_uring_buf_ring_init – Initialise a buffer ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_buf_ring_init(struct io_uring_buf_ring *br);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_buf_ring_init</b>(3) initialises <i>br</i> so that it is ready to be used. It may be called after <b>io_uring_register_buf_ring</b>(3) but must be called before the buffer ring is used in any other way.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>NOTES</h2>
<p>Unless manual setup is needed, it's recommended to use <b>io_uring_setup_buf_ring</b>(3) as it provides a simpler way to setup a provided buffer ring.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_setup_buf_ring</b>(3), <b>io_uring_buf_ring_add</b>(3) <b>io_uring_buf_ring_advance</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3)</p>
