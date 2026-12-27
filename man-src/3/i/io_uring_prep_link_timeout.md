---
title: "io_uring_prep_link_timeout(3)"
name: "io_uring_prep_link_timeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_link_timeout/"
description: "io_uring_prep_link_timeout – a timeout request for linked sqes"
---

<p>io_uring_prep_link_timeout – a timeout request for linked sqes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_link_timeout(struct io_uring_sqe *sqe,
                                const struct __kernel_timespec *ts,
                                unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_link_timeout</b>(3) function prepares a timeout request for linked sqes. The submission queue entry <i>sqe</i> is setup for with timeout specified by <i>ts</i>. The flags argument holds modifier <i>flags</i> for the timeout behaviour of the request.</p>
<p>The <i>ts</i> argument must be filled in with the appropriate information for the timeout. It looks as follows:</p>

<pre>struct __kernel_timespec {
    __kernel_time64_t tv_sec;
    long long tv_nsec;
};
</pre><p>The <i>flags</i> argument may contain:</p>
<dl> 
<dt><b>IORING_TIMEOUT_ABS</b></dt> 
<dd>The value specified in <i>ts</i> is an absolute value rather than a relative one.</dd> 
<dt><b>IORING_TIMEOUT_BOOTTIME</b></dt> 
<dd>The boottime clock source should be used.</dd> 
<dt><b>IORING_TIMEOUT_REALTIME</b></dt> 
<dd>The realtime clock source should be used.</dd> 
<dt><b>IORING_TIMEOUT_ETIME_SUCCESS</b></dt> 
<dd>Consider an expired timeout a success in terms of the posted completion.</dd>
</dl>
<p>It is invalid to create a chain (linked sqes) consisting only of a link timeout request. If all the requests in the chain are completed before timeout, then the link timeout request gets canceled. Upon timeout, all the uncompleted requests in the chain get canceled.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <b>0</b> is returned.</p>
<dl> 
<dt><b>-ETIME</b></dt> 
<dd>The specified timeout occurred and triggered the completion event.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid. For example, two clock sources where given, or the specified timeout seconds or nanoseconds where &lt; 0.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>io_uring was unable to access the data specified by ts.</dd> 
<dt><b>-ECANCELED</b></dt> 
<dd>The timeout was canceled because all submitted requests were completed successfully or one of the requests resulted in failure.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd>The request to which the linked timeout was linked already completed and could not be found when the timer expired.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_prep_timeout</b>(3)</p>
