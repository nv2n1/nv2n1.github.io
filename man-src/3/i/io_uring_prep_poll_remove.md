---
title: "io_uring_prep_poll_remove(3)"
name: "io_uring_prep_poll_remove"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_poll_remove/"
description: "io_uring_prep_poll_remove – prepare a poll deletion request"
---

<p>io_uring_prep_poll_remove – prepare a poll deletion request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_poll_remove(struct io_uring_sqe *sqe,
                               __u64 user_data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_poll_remove</b>(3) function prepares a poll removal request. The submission queue entry <i>sqe</i> is setup to remove a poll request identified by <i>user_data</i></p>
<p>Works like <b>io_uring_prep_cancel</b>(3) except only looks for poll requests. Apart from that, behavior is identical. See that man page for specific details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <b>0</b> is returned.</p>
<dl> 
<dt><b>-ENOENT</b></dt> 
<dd>The request identified by <i>user_data</i> could not be located. This could be because it completed before the cancelation request was issued, or if an invalid identifier is used.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid.</dd> 
<dt><b>-EALREADY</b></dt> 
<dd>The execution state of the request has progressed far enough that cancelation is no longer possible. This should normally mean that it will complete shortly, either successfully, or interrupted due to the cancelation.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_cancel</b>(3)</p>
