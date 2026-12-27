---
title: "io_uring_free_buf_ring(3)"
name: "io_uring_free_buf_ring"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_free_buf_ring/"
description: "io_uring_free_buf_ring – register and free a buffer ring for provided buffers"
---

<p>io_uring_free_buf_ring – register and free a buffer ring for provided buffers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_free_buf_ring(struct io_uring *ring,
                           struct io_uring_buf_ring *br,
                           unsigned int nentries,
                           int bgid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_free_buf_ring</b>(3) function unregisters a previously registered shared buffer ring. The ring must have heen previously returned from <b>io_uring_setup_buf_ring</b>(3)<b>.</b></p>
<p>The <i>ring</i> argument must pointer to the ring for which the provided buffer ring is being registered, <i>br</i> must point to a buffer ring previously returned by <b>io_uring_setup_buf_ring</b>(3)<b>,</b> <i>nentries</i> is the number of entries requested in the buffer ring, and <i>bgid</i> is the buffer group ID that <i>br</i> was setup with.</p>
<p>Under the covers, this function uses <b>io_uring_unregister_buf_ring</b>(3) to unregister the ring, and handles the freeing of the ring rather than letting the application open code it.</p>
<p>Available since 5.19.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_free_buf_ring</b>(3) returns zero. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_setup_buf_ring</b>(3)</p>
