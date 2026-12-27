---
title: "io_uring_register_buffers_update_tag(3)"
name: "io_uring_register_buffers_update_tag"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_buffers_update_tag/"
description: "io_uring_register_buffers – register buffers for fixed buffer operations"
---

<p>io_uring_register_buffers – register buffers for fixed buffer operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_buffers(struct io_uring *ring,
                              const struct iovec *iovecs,
                              unsigned nr_iovecs);
int io_uring_register_buffers_tags(struct io_uring *ring,
                                   const struct iovec *iovecs,
                                   const __u64 *tags,
                                   unsigned nr);
int io_uring_register_buffers_sparse(struct io_uring *ring,
                                     unsigned nr_iovecs);
int io_uring_register_buffers_update_tag(struct io_uring *ring,
                                         unsigned off,
                                         const struct iovec *iovecs,
                                         const __u64 *tags,
                                         unsigned nr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_buffers</b>(3) function registers <i>nr_iovecs</i> number of buffers defined by the array <i>iovecs</i> belonging to the <i>ring</i>.</p>
<p>The <b>io_uring_register_buffers_tags</b>(3) function behaves the same as <b>io_uring_register_buffers</b>(3) function but additionally takes <i>tags</i> parameter. See <b>IORING_REGISTER_BUFFERS2</b> for the resource tagging description.</p>
<p>The <b>io_uring_register_buffers_sparse</b>(3) function registers <i>nr_iovecs</i> empty buffers belonging to the <i>ring</i>. These buffers must be updated before use, using eg <b>io_uring_register_buffers_update_tag</b>(3).</p>
<p>After the caller has registered the buffers, they can be used with one of the fixed buffers functions.</p>
<p>Registered buffers is an optimization that is useful in conjunction with <b>O_DIRECT</b> reads and writes, where it maps the specified range into the kernel once when the buffer is registered rather than doing a map and unmap for each IO every time IO is performed to that region. Additionally, it also avoids manipulating the page reference counts for each IO.</p>
<p>The <b>io_uring_register_buffers_update_tag</b>(3) function updates registered buffers with new ones, either turning a sparse entry into a real one, or replacing an existing entry. The <i>off</i> is offset on which to start the update <i>nr</i> number of buffers defined by the array <i>iovecs</i> belonging to the <i>ring</i>. The <i>tags</i> points to an array of tags. See <b>IORING_REGISTER_BUFFERS2</b> for the resource tagging description.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_register_buffers</b>(3), <b>io_uring_register_buffers_tags</b>(3) and <b>io_uring_register_buffers_sparse</b>(3) return 0. <b>io_uring_register_buffers_update_tag</b>(3) return number of buffers updated. On failure they return <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b>io_uring_get_sqe</b>(3), <b>io_uring_unregister_buffers</b>(3), <b>io_uring_clone_buffers</b>(3), <b>io_uring_register_buf_ring</b>(3), <b>io_uring_prep_read_fixed</b>(3), <b>io_uring_prep_write_fixed</b>(3)</p>
