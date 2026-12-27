---
title: "io_uring_sqring_wait(3)"
name: "io_uring_sqring_wait"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_sqring_wait/"
description: "io_uring_sqring_wait – wait for free space in the SQ ring"
---

<p>io_uring_sqring_wait – wait for free space in the SQ ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_sqring_wait(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>io_uring_sqring_wait</b>(3) allows the caller to wait for space to free up in the SQ ring belonging to the <i>ring</i> param, which happens when the kernel side thread has consumed one or more entries. If the SQ ring is currently non-full, no action is taken.</p>
<p>This feature can only be used when the ring has been setup with <b>IORING_SETUP_SQPOLL</b> and hence is using an offloaded approach to request submissions.</p>
 <h2>RETURN VALUE</h2>
<p>On success it returns the free space. If the kernel does not support the feature, -EINVAL is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_wait_cqe</b>(3), <b>io_uring_wait_cqes</b>(3)</p>
