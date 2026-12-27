---
title: "io_uring_queue_mmap(3)"
name: "io_uring_queue_mmap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_queue_mmap/"
description: "io_uring_queue_mmap – mmap io_uring ring after setup"
---

<p>io_uring_queue_mmap – mmap io_uring ring after setup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_queue_mmap(int fd, struct io_uring_params *p,
                        struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_queue_mmap</b>(3) function maps the io_uring ring file descriptor <i>fd</i> into memory using the parameters in <i>p</i>. The resulting ring is stored in <i>ring</i>.</p>
<p>This function is a helper for applications that need to customize the ring setup process. Most applications should use <b>io_uring_queue_init</b>(3) or <b>io_uring_queue_init_params</b>(3) instead, which call <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2) and this function automatically.</p>
<p>The <i>fd</i> argument should be a file descriptor returned by <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2), and <i>p</i> should contain the parameters returned by the setup call.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or a negative errno value on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2), <b>io_uring_queue_init</b>(3), <b>io_uring_queue_init_params</b>(3), <b>io_uring_queue_exit</b>(3)</p>
