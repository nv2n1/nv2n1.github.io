---
title: "io_uring_prep_send_bundle(3)"
name: "io_uring_prep_send_bundle"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_send_bundle/"
description: "io_uring_prep_send – prepare a send request"
---

<p>io_uring_prep_send – prepare a send request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_send(struct io_uring_sqe *sqe,
                        int sockfd,
                        const void *buf,
                        size_t len,
                        int flags);
void io_uring_prep_sendto(struct io_uring_sqe *sqe,
                          int sockfd,
                          const void *buf,
                          size_t len,
                          int flags,
                          const struct sockaddr *addr,
                          socklen_t addrlen);
void io_uring_prep_send_bundle(struct io_uring_sqe *sqe,
                               int sockfd,
                               size_t len,
                               int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_send</b>(3) function prepares a send request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>sockfd</i> to start sending the data from <i>buf</i> of size <i>len</i> bytes and with modifier flags <i>flags</i>.</p>
<p>After calling this function, additional io_uring internal modifier flags may be set in the SQE <i>ioprio</i> field. The following flags are supported:</p>
<dl> 
<dt><b>IORING_RECVSEND_POLL_FIRST</b></dt> 
<dd>If set, io_uring will assume the socket is currently full and attempting to send data will be unsuccessful. For this case, io_uring will arm internal poll and trigger a send of the data when the socket has space available. If poll does indicate that space is available in the socket, the operation will proceed immediately.  </dd> 
<dt><b>IORING_RECVSEND_BUNDLE</b></dt> 
<dd>If set, the send operation will attempt to fill multiple buffers with rather than just pick a single buffer to fill. To send multiple buffers in a single send, the buffer group ID set in the SQE must be of the ring provided type. If set, the CQE <i>res</i> field indicates the total number of bytes sent, and the buffer ID returned in the CQE <i>flags</i> field indicates the first buffer in the send operation. The application must process the indicated initial buffer ID and until all <i>res</i> bytes have been seen to know which is the last buffer in the send operation. The buffers consumed will be contiguous from the initial buffer, in the order in which they appear in the buffer ring. The CQE struct does not contain the position of the buffer in the buffer ring, therefore in order to identify buffers contained by the bundle, it is advised to maintain the cached head index per buffer ring. This uint16_t index represents the position of the next buffer to be consumed within the ring. Upon completion of a bundle send operation, the cached head index should be incremented accordingly. Sending in bundles can improve performance when more than one chunk of data is available by eliminating redundant round trips through the networking stack.</dd> 
<dt><b>IORING_SEND_VECTORIZED</b></dt> 
<dd>If set, <i>addr must point to an array of</i> <i>struct iovec</i> and <i>len</i> must be the number of vectors in that array. This enables use of vectorized IO for a normal send operation, rather than needing a sendmsg variant to accomplish that.</dd>
</dl>
<p>Note that using <b>IOSQE_IO_LINK</b> with this request type requires the setting of <b>MSG_WAITALL</b> in the <i>flags</i> argument, as a short send isn't a considered an error condition without that being set.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-send/">send</a></b>(2) request. See that man page for details.</p>
<p>The <b>io_uring_prep_sendto</b>(3) function prepares a sendto request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>sockfd</i> to start sending the data from <i>buf</i> of size <i>len</i> bytes and with modifier flags <i>flags</i>. The destination address is specified by <i>addr</i> and <i>addrlen</i> and must be a valid address for the socket type.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) request. See that man page for details.</p>
<p>Both of the above send variants may be used with provided buffers, where rather than pass a buffer in directly with the request, <b>IOSQE_BUFFER_SELECT</b> is set in the SQE <i>flags</i> field, and additionally a buffer group ID is set in the SQE <i>buf_group</i> field. By using provided buffers with send requests, the application can prevent any kind of reordering of the outgoing data which can otherwise occur if the application has more than one send request inflight for a single socket. This provides better pipelining of data, where previously the app needed to manually serialize sends.</p>
<p>The bundle version allows the application to issue a single send request, with a buffer group ID given in the SQE <i>buf_group</i> field, which keeps sending from that buffer group until it runs out of buffers. As with any other request using provided buffers, <b>IOSQE_BUFFER_SELECT</b> must also be set in the SQE <i>flags</i> before submission. Currently <i>len</i> must be given as <b>0</b> otherwise the request will be errored with <b>-EINVAL</b> as the result code. Future versions may allow setting <i>to limit the transfer size. A single CQE is posted for the send, with the result</i> being how many bytes were sent, on success. When used with provided buffers, send or send bundle will contain the starting buffer group ID in the CQE <i>flags</i> field. The number of bytes sent starts from there, and will be in contiguous buffer IDs after that. Send bundle, and send with provided buffers in general, are available since kernel 6.10, and can be further identified by checking for the <b>IORING_FEAT_SEND_BUF_SELECT</b> flag returned in when using <b>io_uring_queue_init_params</b>(3) to setup the ring.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>Despite accepting a size_t number of bytes, these functions can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_buf_ring_init</b>(3), <b>io_uring_buf_ring_add</b>(3), <b><a href="/docs/linux/man/2-send/">send</a></b>(2) <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2)</p>
