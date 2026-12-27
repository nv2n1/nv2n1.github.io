---
title: "io_uring_register_sync_msg(3)"
name: "io_uring_register_sync_msg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_sync_msg/"
description: "io_uring_register_sync_msg – send a synchronous message to another ring"
---

<p>io_uring_register_sync_msg – send a synchronous message to another ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_sync_msg(struct io_uring_sqe *sqe);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_register_sync_msg</b>(3) issues a synchronous MSG_RING request. The <i>sqe</i> parameter must have been cleared and initialized with <b>io_uring_prep_msg_ring</b>(3)<b>.</b></p>
<p>Normally message requests are sent from one ring to another ring. But there are also cases where a source ring is not available, yet it would be convenient to send a message to a destination ring. <b>io_uring_register_sync_msg</b>(3) exists for that purpose. A source ring is not required to send a message to another ring, instead the <i>sqe</i> parameter can be placed on the stack and filled in using the normal message helpers, and then <b>io_uring_register_sync_msg</b>(3) can be called. Since a source ring does not exist, the results of the operation is returned directly rather than via a CQE. On the destination/receiving end, a CQE is posted, as it would have been with a non-sync request.</p>
<p>Only data request are supported, sending files such as setup by <b>io_uring_prep_msg_ring_fd</b>(3) is not supported. The given SQE should be initialized by <b>io_uring_prep_msg_ring</b>(3) or <b>io_uring_prep_msg_ring_cqe_flags</b>(3)<b>,</b> or any other helper that sets up a non-fd message request.</p>
<p>The targeted ring may be any ring that the user has access to, even the ring itself. This request can be used for simple message passing to another ring, allowing 32+64 bits of data to be transferred through the <i>len</i> and <i>data</i> fields. The use case may be anything from simply waking up someone waiting on the targeted ring, or it can be used to pass messages between the two rings.</p>
<p><b>io_uring_prep_msg_ring_cqe_flags</b>(3) is similar to <b>io_uring_prep_msg_ring</b>(3)<b>.</b> But has an addition <i>cqe_flags</i> parameter, which is used to set <i>flags</i> field on CQE side. That way, you can set the CQE flags field <i>cqe-&gt;flags</i> when sending a message. Be aware that io_uring could potentially set additional bits into this field.</p>
<p>Available since kernel 6.13.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or <b>-errno</b> on error.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_prep_msg_ring_cqe_flags</b>(3)<b>,</b> <b>io_uring_prep_msg_ring</b>(3)</p>
