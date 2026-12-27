---
title: "io_uring_mlock_size(3)"
name: "io_uring_mlock_size"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_mlock_size/"
description: "io_uring_mlock_size – get required memlock size for a ring"
---

<p>io_uring_mlock_size – get required memlock size for a ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
ssize_t io_uring_mlock_size(unsigned entries, unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_mlock_size</b>(3) function returns the required <b>RLIMIT_MEMLOCK</b> memory size for an io_uring ring with <i>entries</i> entries and the specified setup <i>flags</i>.</p>
<p>On newer kernels (5.12+), io_uring no longer requires any memlock memory and this function will return 0. On older kernels (5.11 and prior), this returns the required memory so that the caller can ensure that enough <b>RLIMIT_MEMLOCK</b> space is available before setting up a ring.</p>
<p>For more control over the ring parameters, use <b>io_uring_mlock_size_params</b>(3) instead.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the required memlock size in bytes on success, 0 if no memlock is needed, or a negative errno value on error.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_mlock_size_params</b>(3), <b>io_uring_memory_size</b>(3), <b>io_uring_queue_init</b>(3), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)</p>
