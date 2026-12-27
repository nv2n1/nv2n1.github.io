---
title: "io_uring_register_buf_ring(3)"
name: "io_uring_register_buf_ring"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_buf_ring/"
description: "io_uring_register_buf_ring – register buffer ring for provided buffers"
---

<p>io_uring_register_buf_ring – register buffer ring for provided buffers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_buf_ring(struct io_uring *ring,
                               struct io_uring_buf_reg *reg,
                               unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_buf_ring</b>(3) function registers a shared buffer ring to be used with provided buffers. For the request types that support it, provided buffers are given to the ring and one is selected by a request if it has <b>IOSQE_BUFFER_SELECT</b> set in the SQE <i>flags</i>, when the request is ready to receive data. This allows both clear ownership of the buffer lifetime, and a way to have more read/receive type of operations in flight than buffers available.</p>
<p>The <i>reg</i> argument must be filled in with the appropriate information. It looks as follows:</p>

<pre>struct io_uring_buf_reg {
    __u64 ring_addr;
    __u32 ring_entries;
    __u16 bgid;
    __u16 flags;
    __u32 min_left;
    __u32 resv[5];
};
</pre><p>The <i>ring_addr</i> field must contain the address to the memory allocated to fit this ring. The memory must be page aligned and hence allocated appropriately using eg <b><a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a></b>(3) or similar. The size of the ring is the product of <i>ring_entries</i> and the size of <i>struct io_uring_buf</i>. <i>ring_entries</i> is the desired size of the ring, and must be a power-of-2 in size. The maximum size allowed is 2^15 (32768). <i>bgid</i> is the buffer group ID associated with this ring. SQEs that select a buffer have a buffer group associated with them in their <i>buf_group</i> field, and the associated CQEs will have <b>IORING_CQE_F_BUFFER</b> set in their <i>flags</i> member, which will also contain the specific ID of the buffer selected. <i>min_left</i> is the minimum value that should be left in an incrementally consumed buffer ring for the buffer to be considered valid. If not set, defaults to a single byte. Only valid with <b>IOU_PBUF_RING_INC</b> set in <i>flags .</i> The rest of the fields are reserved and must be cleared to zero.</p>
<p>The <i>flags</i> argument can be set to one of the following values:</p>
<dl> 
<dt><b>IOU_PBUF_RING_INC</b></dt> 
<dd>The buffers in this ring can be incrementally consumed. With partial consumption, each completion of a given buffer ID will continue where the previous one left off, or from the start if no completions have been seen yet. When more completions should be expected for a given buffer ID, the CQE will have <b>IORING_CQE_F_BUF_MORE</b> set in the <i>flags</i> member. Available since 6.12.</dd>
</dl>
<p>A shared buffer ring looks as follows:</p>

<pre>struct io_uring_buf_ring {
    union {
        struct {
            __u64 resv1;
            __u32 resv2;
            __u16 resv3;
            __u16 tail;
        };
        struct io_uring_buf bufs[0];
    };
};
</pre><p>where <i>tail</i> is the index at which the application can insert new buffers for consumption by requests, and <i>struct io_uring_buf</i> is buffer definition:</p>

<pre>struct io_uring_buf {
    __u64 addr;
    __u32 len;
    __u16 bid;
    __u16 resv;
};
</pre><p>where <i>addr</i> is the address for the buffer, <i>len</i> is the length of the buffer in bytes, and <i>bid</i> is the buffer ID that will be returned in the CQE once consumed.</p>
<p>Reserved fields must not be touched. Applications must use <b>io_uring_buf_ring_init</b>(3) to initialise the buffer ring before use. Applications may use <b>io_uring_buf_ring_add</b>(3) and <b>io_uring_buf_ring_advance</b>(3) or <b>io_uring_buf_ring_cq_advance</b>(3) to provide buffers, which will set these fields and update the tail.</p>
<p>Available since 5.19.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_register_buf_ring</b>(3) returns 0. On failure it returns <b>-errno</b>.</p> <h2>NOTES</h2>
<p>Unless manual setup is needed, it's recommended to use <b>io_uring_setup_buf_ring</b>(3) as it provides a simpler way to setup a provided buffer ring.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_buf_ring_init</b>(3), <b>io_uring_buf_ring_add</b>(3), <b>io_uring_setup_buf_ring</b>(3), <b>io_uring_buf_ring_advance</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3)</p>
