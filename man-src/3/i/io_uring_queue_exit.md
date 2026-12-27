---
title: "io_uring_queue_exit(3)"
name: "io_uring_queue_exit"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_queue_exit/"
description: "io_uring_queue_exit – tear down io_uring submission and completion queues"
---

<p>io_uring_queue_exit – tear down io_uring submission and completion queues</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_queue_exit(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_queue_exit</b>(3) will release all resources acquired and initialized by <b>io_uring_queue_init</b>(3). It first unmaps the memory shared between the application and the kernel and then closes the io_uring file descriptor.</p>
<p>Some accounting is done asynchronously, so memory locked by <b>io_uring_queue_init</b>(3) may remain locked for a few milliseconds after this function returns.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b>io_uring_queue_init</b>(3)</p>
