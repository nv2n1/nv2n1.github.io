---
title: "io_uring_prep_send_zc_fixed(3)"
name: "io_uring_prep_send_zc_fixed"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_send_zc_fixed/"
description: "io_uring_prep_send_zc – prepare a zerocopy send request"
---

<p>io_uring_prep_send_zc – prepare a zerocopy send request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_send_zc(struct io_uring_sqe *sqe,
                           int sockfd,
                           const void *buf,
                           size_t len,
                           int flags,
                           unsigned zc_flags);
void io_uring_prep_send_zc_fixed(struct io_uring_sqe *sqe,
                                 int sockfd,
                                 const void *buf,
                                 size_t len,
                                 int flags,
                                 unsigned zc_flags);
                                 unsigned buf_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_send_zc</b>(3) function prepares a zerocopy send request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>sockfd</i> to start sending the data from <i>buf</i> of size <i>len</i> bytes with send modifier flags <i>flags</i> and zerocopy modifier flags <i>zc_flags</i>.</p>
<p>The <b>io_uring_prep_send_zc_fixed</b>(3) works just like <b>io_uring_prep_send_zc</b>(3) except it requires the use of buffers that have been registered with <b>io_uring_register_buffers</b>(3). The <i>buf</i> and <i>len</i> arguments must fall within a region specified by <i>buf_index</i> in the previously registered buffer. The buffer need not be aligned with the start of the registered buffer.</p>
<p>See <b>io_uring_prep_send</b>(3) for a description of flags that can be set in the SQE <i>ioprio</i> field. In addition to those, the zero-copy send also supports setting <b>IORING_SEND_ZC_REPORT_USAGE .</b> If set, the notification CQE <i>res</i> field will report the number of bytes that were copied rather than sent with zero copy. A value of <b>0</b> indicates success. If the value is <b>IORING_NOTIF_USAGE_ZC_COPIED ,</b> then data was copied.</p>
<p>As opposed to non-zerocopy send requests, a zerocopy send will usually generate two CQEs. The first CQE holds the result of the send operation itself, and if that CQE has <b>IORING_CQE_F_MORE</b> set in the CQE <i>flags</i> field, then a second notification CQE will be posted for the operation. This second notification tells the application that the memory associated with the send is safe to get reused. The second CQE will have <b>IORING_CQE_F_NOTIF</b> set in the CQE <i>flags</i> field. Also see the <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2) man page for a fuller description of the notification CQE.</p>
<p>Note that using <b>IOSQE_IO_LINK</b> with this request type requires the setting of <b>MSG_WAITALL</b> in the <i>flags</i> argument, as a short send isn't considered an error condition without that being set.</p>
<p>These functions prepare an async zerocopy <b><a href="/docs/linux/man/2-send/">send</a></b>(2) request. See that man page for details. For details on the zerocopy nature of it, see <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2)<b>.</b></p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field. Some common error cases are:</p>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>The <b><a href="/docs/linux/man/1-ulimit/">ulimit</a></b>(1) -l setting is too low to support the size of the attempted zero copy send. Increasing the limit may help</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel ran out of memory.</dd>
</dl> <h2>NOTES</h2>
<p>Despite accepting a size_t number of bytes, these functions can transfer at most INT_MAX bytes per call (the maximum for the underlying syscall interface).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_send</b>(3), <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2)</p>
