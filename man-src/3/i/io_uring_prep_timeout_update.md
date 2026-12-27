---
title: "io_uring_prep_timeout_update(3)"
name: "io_uring_prep_timeout_update"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_timeout_update/"
description: "io_uring_prep_timeout_update – prepare a request to update an existing timeout"
---

<p>io_uring_prep_timeout_update – prepare a request to update an existing timeout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_timeout_update(struct io_uring_sqe *sqe,
                                  const struct __kernel_timespec *ts,
                                  __u64 user_data,
                                  unsigned flags);
void io_uring_prep_timeout_remove(struct io_uring_sqe *sqe,
                                  __u64 user_data,
                                  unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>These functions modify or cancel an existing timeout request. The submission queue entry <i>sqe</i> is setup to arm a timeout update or removal specified by <i>user_data</i> and with modifier flags given by <i>flags</i>. Additionally, the update request includes a <i>ts</i> structure, which contains new timeout information.</p>
<p>For an update request, the <i>flags</i> member may contain a bitmask of the following values:</p>
<dl> 
<dt><b>IORING_TIMEOUT_ABS</b></dt> 
<dd>The value specified in <i>ts</i> is an absolute value rather than a relative one.</dd>
</dl>
<p>The timeout remove command does not currently accept any flags.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <b>0</b> is returned.</p>
<dl> 
<dt><b>-ENOENT</b></dt> 
<dd>The timeout identified by <i>user_data</i> could not be found. It may be invalid, or triggered before the update or removal request was processed.</dd> 
<dt><b>-EALREADY</b></dt> 
<dd>The timeout identified by <i>user_data</i> is already firing and cannot be canceled.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid. For example, two clocksources were given, or the specified timeout seconds or nanoseconds were &lt; 0.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>io_uring was unable to access the data specified by <i>ts</i>.</dd>
</dl> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_timeout</b>(3)</p>
