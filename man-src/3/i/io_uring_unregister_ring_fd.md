---
title: "io_uring_unregister_ring_fd(3)"
name: "io_uring_unregister_ring_fd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_unregister_ring_fd/"
description: "io_uring_unregister_ring_fd – unregister a ring file descriptor"
---

<p>io_uring_unregister_ring_fd – unregister a ring file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_unregister_ring_fd(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_unregister_ring_fd</b>(3) unregisters the file descriptor of the ring.</p>
<p>Unregisters a ring descriptor previously registered with the task. This is done automatically when <b>io_uring_queue_exit</b>(3) is called, but can also be done to free up space for new ring registrations. For more information on ring descriptor registration, see <b>io_uring_register_ring_fd</b>(3)</p>
 <h2>RETURN VALUE</h2>
<p>Returns 1 on success, indicating that one file descriptor was unregistered, or <b>-errno</b> on error.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_ring_fd</b>(3), <b>io_uring_register_files</b>(3)</p>
