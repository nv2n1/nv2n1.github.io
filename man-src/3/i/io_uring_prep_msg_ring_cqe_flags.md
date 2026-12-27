---
title: "io_uring_prep_msg_ring_cqe_flags(3)"
name: "io_uring_prep_msg_ring_cqe_flags"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_msg_ring_cqe_flags/"
description: "io_uring_prep_msg_ring – send a message to another ring"
---

<p>io_uring_prep_msg_ring – send a message to another ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_msg_ring(struct io_uring_sqe *sqe,
                        int fd,
                        unsigned int len,
                        __u64 data,
                        unsigned int flags);
void io_uring_prep_msg_ring_cqe_flags(struct io_uring_sqe *sqe,
                        int fd,
                        unsigned int len,
                        __u64 data,
                        unsigned int flags,
                        unsigned int cqe_flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_prep_msg_ring</b>(3) prepares to send a CQE to an io_uring file descriptor. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i>, which must identify a io_uring context, to post a CQE on that ring where the target CQE <b>res</b> field will contain the content of <i>len</i> and the <b>user_data</b> of <i>data</i> with the request modifier flags set by <i>flags</i>. Currently there are no valid flag modifiers, this field must contain <b>0</b>.</p>
<p>The targeted ring may be any ring that the user has access to, even the ring itself. This request can be used for simple message passing to another ring, allowing 32+64 bits of data to be transferred through the <i>len</i> and <i>data</i> fields. The use case may be anything from simply waking up someone waiting on the targeted ring, or it can be used to pass messages between the two rings.</p>
<p><b>io_uring_prep_msg_ring_cqe_flags</b>(3) is similar to <b>io_uring_prep_msg_ring</b>(3)<b>.</b> But has an addition <i>cqe_flags</i> parameter, which is used to set <i>flags</i> field on CQE side. That way, you can set the CQE flags field <i>cqe-&gt;flags</i> when sending a message. Be aware that io_uring could potentially set additional bits into this field.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field.</p>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel was unable to allocate memory for the request.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid.</dd> 
<dt><b>-EBADFD</b></dt> 
<dd>The descriptor passed in <i>fd</i> does not refer to an io_uring file descriptor, or the ring is in a disabled state.</dd> 
<dt><b>-EOVERFLOW</b></dt> 
<dd>The kernel was unable to fill a CQE on the target ring. This can happen if the target CQ ring is in an overflow state and the kernel wasn't able to allocate memory for a new CQE entry.</dd>
</dl>
