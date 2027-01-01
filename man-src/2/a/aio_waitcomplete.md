---
title: "aio_waitcomplete(2)"
name: "aio_waitcomplete"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aio_waitcomplete/"
description: "aio_waitcomplete – wait for the next completion of an aio request"
---

<p><code>aio_waitcomplete</code> – wait for the next completion of an aio request</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
ssize_t
aio_waitcomplete(struct aiocb **iocbp, struct timespec *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aio_waitcomplete</code>() system call waits for completion of an asynchronous I/O request. Upon completion, <code>aio_waitcomplete</code>() returns the result of the function and sets <var>iocbp</var> to point to the structure associated with the original request. If an asynchronous I/O request is completed before <code>aio_waitcomplete</code>() is called, it returns immediately with the completed request.</p>
<p>If <var>timeout</var> is a non-NULL pointer, it specifies a maximum interval to wait for a asynchronous I/O request to complete. If <var>timeout</var> is a NULL pointer, <code>aio_waitcomplete</code>() waits indefinitely. To effect a poll, the <var>timeout</var> argument should be non-NULL, pointing to a zero-valued timeval structure.</p>
<p>The <code>aio_waitcomplete</code>() system call also serves the function of <code>aio_return</code>(), thus <code>aio_return</code>() should not be called for the control block returned in <var>iocbp</var>.</p> <h2>RETURN VALUES</h2>
<p>If an asynchronous I/O request has completed, <var>iocbp</var> is set to point to the control block passed with the original request, and the status is returned as described in <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), or <a href="/docs/linux/man/2-fsync/">fsync</a>(2). On failure, <code>aio_waitcomplete</code>() returns <code>-1</code>, sets iocbp to <code>NULL</code> and sets <var>errno</var> to indicate the error condition.</p> <h2>ERRORS</h2>
<p>The <code>aio_waitcomplete</code>() system call fails if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The specified time limit is invalid.</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The process has not yet called <code>aio_read</code>() or <code>aio_write</code>().</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>A signal was delivered before the timeout expired and before any asynchronous I/O requests completed.</dd> 
<dt>[<code>EWOULDBLOCK</code>]</dt> <dd style="width: auto;"> </dd> 
<dt>[<code>EINPROGRESS</code>]</dt> 
<dd>The specified time limit expired before any asynchronous I/O requests completed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>aio_cancel(2), aio_error(2), aio_read(2), aio_return(2), aio_suspend(2), aio_write(2), <a href="/docs/linux/man/2-fsync/">fsync</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), aio(4)</p> <h2>STANDARDS</h2>
<p>The <code>aio_waitcomplete</code>() system call is a FreeBSD-specific extension.</p> <h2>HISTORY</h2>
<p>The <code>aio_waitcomplete</code>() system call first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>aio_waitcomplete</code>() system call and this manual page were written by Christopher M Sedore &lt;<a href="mailto:cmsedore@maxwell.syr.edu">cmsedore@maxwell.syr.edu</a>&gt;.</p>
