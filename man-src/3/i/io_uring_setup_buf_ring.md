---
title: "io_uring_setup_buf_ring(3)"
name: "io_uring_setup_buf_ring"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_setup_buf_ring/"
description: "io_uring_setup_buf_ring – setup and register buffer ring for provided buffers"
---

<p>io_uring_setup_buf_ring – setup and register buffer ring for provided buffers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
struct io_uring_buf_ring *io_uring_setup_buf_ring(struct io_uring *ring,
                                                  unsigned int nentries,
                                                  int bgid,
                                                  unsigned int flags,
                                                  int *err);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_setup_buf_ring</b>(3) function registers a shared buffer ring to be used with provided buffers. For the request types that support it, provided buffers are given to the ring and one is selected by a request if it has <b>IOSQE_BUFFER_SELECT</b> set in the SQE <i>flags</i>, when the request is ready to receive data. This allows both clear ownership of the buffer lifetime, and a way to have more read/receive type of operations in flight than buffers available.</p>
<p>The <i>ring</i> argument must be a pointer to the ring for which the provided buffer ring is being registered, <i>nentries</i> is the number of entries requested in the buffer ring. This argument must be a power-of 2 in size, and can be up to 32768 in size. <i>bgid</i> is the chosen buffer group ID, <i>flags</i> are modifier flags for the operation, and <i>*err</i> is a pointer to an integer for the error value if any part of the ring allocation and registration fails.</p>
<p>The <i>flags</i> argument can be set to one of the following values:</p>
<dl> 
<dt><b>IOU_PBUF_RING_INC</b></dt> 
<dd>The buffers in this ring can be incrementally consumed. With partial consumption, each completion of a given buffer ID will continue where the previous one left off, or from the start if no completions have been seen yet. When more completions should be expected for a given buffer ID, the CQE will have <b>IORING_CQE_F_BUF_MORE</b> set in the <i>flags</i> member. Available since 6.12.</dd>
</dl>
<p>Under the covers, this function uses <b>io_uring_register_buf_ring</b>(3) to register the ring, and handles the allocation of the ring rather than letting the application open code it.</p>
<p>To unregister and free a buffer group ID setup with this function, the application must call <b>io_uring_free_buf_ring</b>(3)<b>.</b></p>
<p>Available since 5.19.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_setup_buf_ring</b>(3) returns a pointer to the buffer ring. On failure it returns <b>NULL</b> and sets <i>*err</i> to -errno.</p> <h2>NOTES</h2>
<p>Note that even if the kernel supports this feature, registering a provided buffer ring may still fail with <b>-EINVAL</b> if the host is a 32-bit architecture and the memory being passed in resides in high memory.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_buf_ring</b>(3), <b>io_uring_buf_ring_init</b>(3), <b>io_uring_buf_ring_add</b>(3), <b>io_uring_buf_ring_advance</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3)</p>
