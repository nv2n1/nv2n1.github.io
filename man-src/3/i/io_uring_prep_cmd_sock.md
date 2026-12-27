---
title: "io_uring_prep_cmd_sock(3)"
name: "io_uring_prep_cmd_sock"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_cmd_sock/"
description: "io_uring_prep_cmd_sock – prepare a command request for a socket"
---

<p>io_uring_prep_cmd_sock – prepare a command request for a socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_cmd_sock(struct io_uring_sqe *sqe,
                            int cmd_op,
                            int fd,
                            int level,
                            int optname,
                            void *optval,
                            int optlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_cmd_sock</b>(3) function prepares an cmd request for a socket. The submission queue entry <i>sqe</i> is setup to use the socket file descriptor pointed to by <i>fd</i> to start an command operation defined by <i>cmd_op.</i></p>
<p>This is a generic function, and each command has their own individual <i>level, optname, optval</i> values. The optlen defines the size pointed by <i>optval.</i></p>
 <h2>Available commands</h2>
<dl> 
<dt><b>SOCKET_URING_OP_SIOCINQ</b></dt> 
<dd>Returns the amount of queued unread data in the receive buffer. The socket must not be in LISTEN state, otherwise an error <b>-EINVAL</b> is returned in the CQE <i>res</i> field. The following arguments are not used for this command <i>level, optname, optval</i> and <i>optlen.</i> <p>Negative return value means an error.</p> <p>For more information about this command, please check <b><a href="/docs/linux/man/7-unix/">unix</a>(7).</b></p> <p>Available since 6.7.</p>  </dd> 
<dt><b>SOCKET_URING_OP_SIOCOUTQ</b></dt> 
<dd>Returns the amount of unsent data in the socket send queue. The socket must not be in LISTEN state, otherwise an error <b>-EINVAL</b> is returned in the CQE <i>res.</i> field. The following arguments are not used for this command <i>level, optname, optval</i> and <i>optlen.</i> <p>Negative return value means an error.</p> <p>For more information about this command, please check <b><a href="/docs/linux/man/7-unix/">unix</a>(7).</b></p>  </dd> 
<dt><b>SOCKET_URING_OP_GETSOCKOPT</b></dt> 
<dd>Command to get options for the socket referred to by the socket file descriptor <i>fd.</i> The arguments are similar to the <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</b> system call. <p>The <b>SOCKET_URING_OP_GETSOCKOPT</b> command is limited to <b>SOL_SOCKET</b> <i>level.</i></p> <p>Differently from the <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2)</b> system call, the updated <i>optlen</i> value is returned in the CQE <i>res</i> field, on success. On failure, the CQE <i>res</i> contains a negative error number.</p>  </dd> 
<dt><b>SOCKET_URING_OP_SETSOCKOPT</b></dt> 
<dd>Command to set options for the socket referred to by the socket file descriptor <i>fd.</i> The arguments are similar to the <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</b> system call. <p>Available since 6.7.</p>  </dd> 
<dt><b>SOCKET_URING_OP_TX_TIMESTAMP</b></dt> 
<dd>Retrieve transmit timestamps from the socket's error queue. This provides an alternative to the traditional <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2)</b> error queue interface for obtaining TX timestamps. <p>The command operates in a polled multishot mode: io_uring will poll the socket and keep posting timestamps as CQEs until the request is cancelled or fails. The ring must be created with <b>IORING_SETUP_CQE32</b> or <b>IORING_SETUP_CQE_MIXED</b> to provide space for the timestamp data.</p> <p>The socket must first be configured for timestamping via <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</b> with <b>SO_TIMESTAMPING</b> at the <b>SOL_SOCKET</b> level, specifying the desired timestamp types (e.g. <b>SOF_TIMESTAMPING_TX_SOFTWARE</b>, <b>SOF_TIMESTAMPING_TX_SCHED</b>, <b>SOF_TIMESTAMPING_TX_ACK</b>) along with <b>SOF_TIMESTAMPING_SOFTWARE</b> and <b>SOF_TIMESTAMPING_OPT_TSONLY</b>.</p> <p>The following arguments are not used for this command: <i>level, optname, optval</i> and <i>optlen.</i></p> <p>Each timestamp is delivered as a CQE with <b>IORING_CQE_F_MORE</b> set in <i>cqe-&gt;flags</i> to indicate more timestamps may follow. The <i>cqe-&gt;res</i> field contains the timestamp key (<i>tskey</i>), which corresponds to the byte offset (for TCP) or packet count (for UDP). The timestamp type (<i>SCM_TSTAMP_SCHED</i>, <i>SCM_TSTAMP_SND</i> or <i>SCM_TSTAMP_ACK</i>) is stored in the upper bits of <i>cqe-&gt;flags</i> at offset <b>IORING_TIMESTAMP_TYPE_SHIFT</b>. If the timestamp is a hardware timestamp, the <b>IORING_CQE_F_TSTAMP_HW</b> flag is set.</p> <p>The actual timestamp value is stored in the extended CQE area as a <b>struct io_timespec</b> (with 64-bit <i>tv_sec</i> and <i>tv_nsec</i> fields), accessible at <i>(cqe + 1)</i>.</p> <p>The final CQE will not have <b>IORING_CQE_F_MORE</b> set, and its <i>cqe-&gt;res</i> will contain 0 on success or a negative error code on failure.</p> <p>Available since 6.17.</p>  </dd> 
<dt><b>SOCKET_URING_OP_GETSOCKNAME</b></dt> 
<dd>Returns the current address to which the socket is bound. The result is stored in the buffer pointed to by <i>optval,</i> which should be a pointer to a <i>struct sockaddr</i> (or appropriate variant). The <i>optlen</i> argument specifies the size of the buffer. On success, the CQE <i>res</i> field contains the actual size of the socket address. If the buffer is too small, the result is truncated. <p>This is the io_uring equivalent of <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2).</p> <p>Available since 6.19.</p>  </dd>
</dl> <h2>NOTES</h2>
<p>The memory block pointed by <i>optval</i> needs to be valid/live until the CQE returns.</p>
 <h2>RETURN VALUE</h2>
<p>Dependent on the command.</p>
 <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
