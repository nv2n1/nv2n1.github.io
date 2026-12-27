---
title: "io_uring_prep_sendmsg_zc_fixed(3)"
name: "io_uring_prep_sendmsg_zc_fixed"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_sendmsg_zc_fixed/"
description: "io_uring_prep_sendmsg_zc_fixed – prepare a zero-copy sendmsg using fixed buffers"
---

<p>io_uring_prep_sendmsg_zc_fixed – prepare a zero-copy sendmsg using fixed buffers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_sendmsg_zc_fixed(struct io_uring_sqe *sqe,
                                    int fd,
                                    const struct msghdr *msg,
                                    unsigned flags,
                                    unsigned buf_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_sendmsg_zc_fixed</b>(3) function prepares a zero-copy sendmsg request using fixed (registered) buffers. The submission queue entry <i>sqe</i> is setup to send data on the socket indicated by the file descriptor <i>fd</i> using the message structure <i>msg</i>.</p>
<p>The <i>flags</i> argument contains flags for the sendmsg operation, as described in <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2).</p>
<p>The <i>buf_index</i> specifies the index of the registered buffer set to use. The buffers in <i>msg</i> must be part of the registered buffer set previously registered with <b>io_uring_register_buffers</b>(3).</p>
<p>Zero-copy sends avoid copying data from user to kernel space, improving performance for large transfers. Using fixed buffers additionally avoids the overhead of mapping buffers for each I/O operation.</p>
<p>Note that zero-copy sends require the application to wait for a notification before reusing the buffer. See <b>io_uring_prep_send_zc</b>(3) for more details on zero-copy semantics.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation, the number of bytes sent on success. On error, a negative errno value is returned.</p>
<p>Despite accepting an array of iovec's with a size_t number of bytes each, this function can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_sendmsg_zc</b>(3), <b>io_uring_prep_sendmsg</b>(3), <b>io_uring_prep_send_zc_fixed</b>(3), <b>io_uring_register_buffers</b>(3), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2)</p>
