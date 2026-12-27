---
title: "io_uring_prep_sendmsg_zc(3)"
name: "io_uring_prep_sendmsg_zc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_sendmsg_zc/"
description: "io_uring_prep_sendmsg – prepare a sendmsg request"
---

<p>io_uring_prep_sendmsg – prepare a sendmsg request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_sendmsg(struct io_uring_sqe *sqe,
                           int fd,
                           const struct msghdr *msg,
                           unsigned flags);
void io_uring_prep_sendmsg_zc(struct io_uring_sqe *sqe,
                              int fd,
                              const struct msghdr *msg,
                              unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_sendmsg</b>(3) function prepares a sendmsg request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start sending the data indicated by <i>msg</i> with the <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) defined flags in the <i>flags</i> argument.</p>
<p>The <b>io_uring_prep_sendmsg_zc</b>(3) accepts the same parameters as <b>io_uring_prep_sendmsg</b>(3) but prepares a zerocopy sendmsg request.</p>
<p>See <b>io_uring_prep_send</b>(3) for a description of flags that can be set in the SQE <i>ioprio</i> field. In addition to those, the zero-copy send also supports setting <b>IORING_SEND_ZC_REPORT_USAGE .</b> If set, the notification CQE <i>res</i> field will report the number of bytes that were copied rather than sent with zero copy. A value of <b>0</b> indicates success. If the value is <b>IORING_NOTIF_USAGE_ZC_COPIED ,</b> then data was copied.</p>
<p>As opposed to non-zerocopy send requests, a zerocopy send will usually generate two CQEs. The first CQE holds the result of the send operation itself, and if that CQE has <b>IORING_CQE_F_MORE</b> set in the CQE <i>flags</i> field, then a second notification CQE will be posted for the operation. This second notification tells the application that the memory associated with the send is safe to get reused. The second CQE will have <b>IORING_CQE_F_NOTIF</b> set in the CQE <i>flags</i> field. Also see the <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2) man page for a fuller description of the notification CQE.</p>
<p>Note that using <b>IOSQE_IO_LINK</b> with this request type requires the setting of <b>MSG_WAITALL</b> in the <i>flags</i> argument, as a short send isn't considered an error condition without that being set.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field. Some common error cases are:</p>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>The <b><a href="/docs/linux/man/1-ulimit/">ulimit</a></b>(1) -l setting is too low to support the size of the attempted zero copy send. Increasing the limit may help</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel ran out of memory.</dd>
</dl> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p>
<p>Despite accepting an array of iovec's with a size_t number of bytes each, these functions can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_buf_ring_init</b>(3), <b>io_uring_buf_ring_add</b>(3), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2)</p>
