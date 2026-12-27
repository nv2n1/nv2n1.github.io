---
title: "io_uring_close_ring_fd(3)"
name: "io_uring_close_ring_fd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_close_ring_fd/"
description: "io_uring_close_ring_fd – close a ring file descriptor and use it only via registered index"
---

<p>io_uring_close_ring_fd – close a ring file descriptor and use it only via registered index</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_close_ring_fd(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_close_ring_fd</b>(3) closes the ring file descriptor, which must have been previously registered. The file will remain open, but accessible only via the registered index, not via any file descriptor. Subsequent liburing calls will continue to work, using the registered ring fd.</p>
<p>The kernel must support <b>IORING_FEAT_REG_REG_RING</b>.</p>
<p>Libraries that must avoid disrupting their users' uses of file descriptors, and must continue working even in the face of <b><a href="/docs/linux/man/2-close_range/">close_range</a></b>(2) and similar, can use <b>io_uring_close_ring_fd</b>(3) to work with liburing without having any open file descriptor.</p>
 <h2>NOTES</h2>
<p>Each thread that wants to make use of io_uring must register the fd. A library that may get called from arbitrary theads may need to detect when it gets called on a previously unseen thread and create and register a ring for that thread.</p> <h2>RETURN VALUE</h2>
<p>Returns 1 on success, or <b>-errno</b> on error.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_ring_fd</b>(3)</p>
