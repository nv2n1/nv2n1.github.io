---
title: "io_uring_prep_msg_ring_fd_alloc(3)"
name: "io_uring_prep_msg_ring_fd_alloc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_msg_ring_fd_alloc/"
description: "io_uring_prep_msg_ring_fd – send a direct descriptor to another ring"
---

<p>io_uring_prep_msg_ring_fd – send a direct descriptor to another ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_msg_ring_fd(struct io_uring_sqe *sqe,
                        int fd,
                        int source_fd,
                        int target_fd,
                        __u64 data,
                        unsigned int flags);
void io_uring_prep_msg_ring_fd_alloc(struct io_uring_sqe *sqe,
                        int fd,
                        int source_fd,
                        __u64 data,
                        unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_prep_msg_ring_fd</b>(3) prepares an SQE to send a direct file descriptor to another ring. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i>, which must identify a target io_uring context, to send the locally registered file descriptor with value <i>source_fd</i> to the destination ring into index <i>target_fd</i> and passing <i>data</i> as the user data in the target CQE with the request modifier flags set by <i>flags</i>. Currently there are no valid flag modifiers, this field must contain <b>0</b>.</p>
<p><b>io_uring_prep_msg_ring_fd_alloc</b>(3) is similar to <b>io_uring_prep_msg_ring_fd</b>(3)<b>,</b> but doesn't specify a target index for the direct descriptor. Instead, this index is allocated in the target ring and returned in the CQE <i>res</i> field.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field.</p>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel was unable to allocate memory for the request.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>Target ring is identical to the source ring.</dd> 
<dt><b>-EBADFD</b></dt> 
<dd>The descriptor passed in <i>fd</i> does not refer to an io_uring file descriptor, or the ring is in a disabled state.</dd> 
<dt><b>-EOVERFLOW</b></dt> 
<dd>The kernel was unable to fill a CQE on the target ring. This can happen if the target CQ ring is in an overflow state and the kernel wasn't able to allocate memory for a new CQE entry.</dd> 
<dt><b>-ENFILE</b></dt> 
<dd>The direct descriptor table in the target ring was full, no new descriptors could be successfully allocated.</dd>
</dl>
