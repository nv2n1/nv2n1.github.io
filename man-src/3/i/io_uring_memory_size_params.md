---
title: "io_uring_memory_size_params(3)"
name: "io_uring_memory_size_params"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_memory_size_params/"
description: "io_uring_memory_size_params – get memory size needed for a ring with params"
---

<p>io_uring_memory_size_params – get memory size needed for a ring with params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
ssize_t io_uring_memory_size_params(unsigned entries, struct io_uring_params *p);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_memory_size_params</b>(3) function returns the total memory size needed for an io_uring ring with <i>entries</i> entries and the parameters specified in <i>p</i>.</p>
<p>This is useful for applications that want to pre-allocate memory for a ring or want to know the memory footprint before creating a ring.</p>
<p>This function provides more control than <b>io_uring_memory_size</b>(3) by allowing the caller to specify full ring parameters including CQ size via <i>p-&gt;cq_entries</i> when <b>IORING_SETUP_CQSIZE</b> is set in <i>p-&gt;flags</i>.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the required memory size in bytes on success, or a negative errno value on error.</p>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>Invalid entries value (0 or too large without IORING_SETUP_CLAMP).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_memory_size</b>(3), <b>io_uring_mlock_size_params</b>(3), <b>io_uring_queue_init_params</b>(3)</p>
