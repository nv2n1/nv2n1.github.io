---
title: "io_uring_prep_recvmsg_multishot(3)"
name: "io_uring_prep_recvmsg_multishot"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_recvmsg_multishot/"
description: "io_uring_prep_recvmsg – prepare a recvmsg request"
---

<p>io_uring_prep_recvmsg – prepare a recvmsg request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_recvmsg(struct io_uring_sqe *sqe,
                           int fd,
                           struct msghdr *msg,
                           unsigned flags);
void io_uring_prep_recvmsg_multishot(struct io_uring_sqe *sqe,
                                     int fd,
                                     struct msghdr *msg,
                                     unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_recvmsg</b>(3) function prepares a recvmsg request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start receiving the data indicated by <i>msg</i> with the <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) defined flags in the <i>flags</i> argument.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) request. See that man page for details on the arguments specified to this prep helper.</p>
<p>The multishot version allows the application to issue a single receive request, which repeatedly posts a CQE when data is available. It requires the <b>IOSQE_BUFFER_SELECT</b> flag to be set and no <b>MSG_WAITALL</b> flag to be set. Therefore each CQE will take a buffer out of a provided buffer pool for receiving. The application should check the flags of each CQE, regardless of its result. If a posted CQE does not have the <b>IORING_CQE_F_MORE</b> flag set, then the multishot receive is done and the application must issue a new request if it still wishes to receive data from the socket.</p>
<p>Unlike <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), multishot recvmsg will prepend a <i>struct io_uring_recvmsg_out</i> which describes the layout of the rest of the buffer in combination with the initial <i>struct msghdr</i> submitted with the request. See <b>io_uring_recvmsg_out</b>(3) for more information on accessing the data.</p>
<p>Multishot variants are available since kernel 6.0.</p>
<p>After calling this function, additional io_uring internal modifier flags may be set in the SQE <i>ioprio</i> field. The following flags are supported:</p>
<dl> 
<dt><b>IORING_RECVSEND_POLL_FIRST</b></dt> 
<dd>If set, io_uring will assume the socket is currently empty and attempting to receive data will be unsuccessful. For this case, io_uring will arm internal poll and trigger a receive of the data when the socket has data to be read. This initial receive attempt can be wasteful for the case where the socket is expected to be empty, setting this flag will bypass the initial receive attempt and go straight to arming poll. If poll does indicate that data is ready to be received, the operation will proceed. <p>Can be used with the CQE <b>IORING_CQE_F_SOCK_NONEMPTY</b> flag, which io_uring will set on CQEs after a <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2) or <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) operation. If set, the socket still had data to be read after the operation completed. Both these flags are available since 5.19.</p> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p>
<p>Despite accepting an array of iovec's with a size_t number of bytes each, these functions can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_buf_ring_init</b>(3), <b>io_uring_buf_ring_add</b>(3), <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2)</p>
