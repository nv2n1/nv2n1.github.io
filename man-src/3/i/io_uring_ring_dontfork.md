---
title: "io_uring_ring_dontfork(3)"
name: "io_uring_ring_dontfork"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_ring_dontfork/"
description: "io_uring_ring_dontfork – prevent ring memory from being shared after fork"
---

<p>io_uring_ring_dontfork – prevent ring memory from being shared after fork</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_ring_dontfork(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_ring_dontfork</b>(3) function ensures that the mmap'ed rings for the io_uring instance <i>ring</i> are not available to a child process after a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p>
<p>This function uses <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) with <b>MADV_DONTFORK</b> on the mmap'ed ranges to prevent them from being shared with child processes. This is useful when the parent wants exclusive access to the ring and doesn't want the child to be able to access or interfere with it.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init</b>(3), <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)</p>
