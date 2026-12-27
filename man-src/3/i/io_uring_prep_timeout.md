---
title: "io_uring_prep_timeout(3)"
name: "io_uring_prep_timeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_timeout/"
description: "io_uring_prep_timeout – prepare a timeout request"
---

<p>io_uring_prep_timeout – prepare a timeout request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_timeout(struct io_uring_sqe *sqe,
                           const struct __kernel_timespec *ts,
                           unsigned count,
                           unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_timeout</b>(3) function prepares a timeout request. The submission queue entry <i>sqe</i> is setup to arm a timeout specified by <i>ts</i> and with a timeout count of <i>count</i> completion entries. The <i>flags</i> argument holds modifier flags for the request.</p>
<p>This request type can be used as a timeout waking anyone sleeping for events on the CQ ring. The <i>flags</i> argument may contain:</p>
<dl> 
<dt><b>IORING_TIMEOUT_ABS</b></dt> 
<dd>The value specified in <i>ts</i> is an absolute value rather than a relative one.</dd> 
<dt><b>IORING_TIMEOUT_BOOTTIME</b></dt> 
<dd>The boottime clock source should be used.</dd> 
<dt><b>IORING_TIMEOUT_REALTIME</b></dt> 
<dd>The realtime clock source should be used.</dd> 
<dt><b>IORING_TIMEOUT_ETIME_SUCCESS</b></dt> 
<dd>Consider an expired timeout a success in terms of the posted completion. This means it will not sever dependent links, as a failed request normally would. The posted CQE result code will still contain <b>-ETIME</b> in the <i>res</i> value.</dd> 
<dt><b>IORING_TIMEOUT_MULTISHOT</b></dt> 
<dd>The request will return multiple timeout completions. The completion flag IORING_CQE_F_MORE is set if more timeouts are expected. The value specified in <i>count</i> is the number of repeats. A value of 0 means the timeout is indefinite and can only be stopped by a removal request. Available since the 6.4 kernel.</dd> 
<dt><b>IORING_TIMEOUT_IMMEDIATE_ARG</b></dt> 
<dd>The timeout value is stored directly in the SQE as a nanosecond value rather than as a pointer to a <b>struct __kernel_timespec.</b> When this flag is set, the <i>ts</i> argument to <b>io_uring_prep_timeout</b>(3) is reinterpreted as a nanosecond value (cast to a <b>__u64</b>) rather than a pointer. This avoids the need to keep a timespec structure valid in user memory until the request is submitted. Available since the 7.1 kernel.</dd>
</dl>
<p>If no alternate clock source is given in the above flags, then <b>CLOCK_MONOTONIC</b> is used.</p>
<p>The timeout completion event will trigger if either the specified timeout has occurred, or the specified number of events to wait for have been posted to the CQ ring.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <b>0</b> is returned.</p>
<dl> 
<dt><b>-ETIME</b></dt> 
<dd>The specified timeout occurred and triggered the completion event.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid. For example, two clocksources were given, the specified timeout seconds or nanoseconds were &lt; 0.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>io_uring was unable to access the data specified by <i>ts</i>.</dd> 
<dt><b>-ECANCELED</b></dt> 
<dd>The timeout was canceled by a removal request.</dd>
</dl> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_timeout_remove</b>(3), <b>io_uring_prep_timeout_update</b>(3)</p>
