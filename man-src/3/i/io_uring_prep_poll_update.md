---
title: "io_uring_prep_poll_update(3)"
name: "io_uring_prep_poll_update"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_poll_update/"
description: "io_uring_prep_poll_update – update an existing poll request"
---

<p>io_uring_prep_poll_update – update an existing poll request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;poll.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_poll_update(struct io_uring_sqe *sqe,
                               __u64 old_user_data,
                               __u64 new_user_data,
                               unsigned poll_mask,
                               unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_poll_update</b>(3) function prepares a poll update request. The submission queue entry <i>sqe</i> is setup to update a poll request identified by <i>old_user_data</i>, replacing it with the <i>new_user_data</i> information. The <i>poll_mask</i> arguments contains the new mask to use for the poll request, and <i>flags</i> argument contains modifier flags telling io_uring what fields to update.</p>
<p>The <i>flags</i> modifier flags is a bitmask and may contain and OR'ed mask of:</p>
<dl> 
<dt><b>IORING_POLL_UPDATE_EVENTS</b></dt> 
<dd>If set, the poll update request will replace the existing events being waited for with the ones specified in the <i>poll_mask</i> argument to the function. Note that only the lower 16 bits of events can be updated. This includes things like <b>EPOLLIN</b> and <b>EPOLLOUT .</b> Higher order masks/settings are included as internal state, and cannot be modified. That includes settings like <b>EPOLLONESHOT ,</b> <b>EPOLLEXCLUSIVE ,</b> and <b>EPOLLET .</b> If an application wishes to modify these, it must cancel/remove the existing poll request and arm a new one.</dd> 
<dt><b>IORING_POLL_UPDATE_USER_DATA</b></dt> 
<dd>If set, the poll update request will update the existing user_data of the request with the value passed in as the <i>new_user_data</i> argument.</dd> 
<dt><b>IORING_POLL_ADD_MULTI</b></dt> 
<dd>If set, this will change the poll request from a singleshot to a multishot request. This must be used along with <b>IORING_POLL_UPDATE_EVENTS</b> as the event field must be updated to enable multishot.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <b>0</b> is returned.</p>
<dl> 
<dt><b>-ENOENT</b></dt> 
<dd>The request identified by <i>user_data</i> could not be located. This could be because it completed before the cancelation request was issued, or if an invalid identifier is used.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid.</dd> 
<dt><b>-EALREADY</b></dt> 
<dd>The execution state of the request has progressed far enough that cancelation is no longer possible. This should normally mean that it will complete shortly, either successfully, or interrupted due to the cancelation.</dd> 
<dt><b>-ECANCELED</b></dt> 
<dd><b>IORING_POLL_UPDATE_EVENTS</b> was set and an error occurred re-arming the poll request with the new mask. The original poll request is terminated if this happens, and that termination CQE will contain the reason for the error re-arming.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_poll_add</b>(3), <b>io_uring_prep_poll_multishot</b>(3)</p>
