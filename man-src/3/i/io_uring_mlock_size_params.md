---
title: "io_uring_mlock_size_params(3)"
name: "io_uring_mlock_size_params"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_mlock_size_params/"
description: "io_uring_mlock_size_params – get required memlock size for a ring with params"
---

<p>io_uring_mlock_size_params – get required memlock size for a ring with params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
ssize_t io_uring_mlock_size_params(unsigned entries, struct io_uring_params *p);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_mlock_size_params</b>(3) function returns the required <b>RLIMIT_MEMLOCK</b> memory size for an io_uring ring with <i>entries</i> entries and the parameters specified in <i>p</i>.</p>
<p>On newer kernels (5.12+), io_uring no longer requires any memlock memory and this function will return 0. On older kernels (5.11 and prior), this returns the required memory so that the caller can ensure that enough <b>RLIMIT_MEMLOCK</b> space is available before setting up a ring.</p>
<p>This function provides more control than <b>io_uring_mlock_size</b>(3) by allowing the caller to specify full ring parameters including CQ size via <i>p-&gt;cq_entries</i> when <b>IORING_SETUP_CQSIZE</b> is set in <i>p-&gt;flags</i>.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the required memlock size in bytes on success, 0 if no memlock is needed, or a negative errno value on error.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_mlock_size</b>(3), <b>io_uring_memory_size_params</b>(3), <b>io_uring_queue_init_params</b>(3), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)</p>
