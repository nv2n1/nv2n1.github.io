---
title: "io_uring_register_ring_fd(3)"
name: "io_uring_register_ring_fd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_ring_fd/"
description: "io_uring_register_ring_fd – register a ring file descriptor"
---

<p>io_uring_register_ring_fd – register a ring file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_ring_fd(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_register_ring_fd</b>(3) registers the file descriptor of the ring.</p>
<p>Whenever <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2) is called to submit request or wait for completions, the kernel must grab a reference to the file descriptor. If the application using io_uring is threaded, the file table is marked as shared, and the reference grab and put of the file descriptor count is more expensive than it is for a non-threaded application.</p>
<p>Similarly to how io_uring allows registration of files, this allow registration of the ring file descriptor itself. This reduces the overhead of the <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2) system call.</p>
<p>If an application using liburing is threaded, then an application should call this function to register the ring descriptor when a ring is set up. See NOTES for restrictions when a ring is shared.</p>
<p>Available since kernel 5.18.</p>
 <h2>NOTES</h2>
<p>When the ring descriptor is registered, it is stored internally in the <i>struct io_uring</i> structure. For applications that share a ring between threads, for example having one thread do submits and another reap events, then this optimization cannot be used as each thread may have a different index for the registered ring fd.</p> <h2>RETURN VALUE</h2>
<p>Returns 1 on success, indicating that one file descriptor was registered, or <b>-errno</b> on error.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_unregister_ring_fd</b>(3), <b>io_uring_register_files</b>(3)</p>
