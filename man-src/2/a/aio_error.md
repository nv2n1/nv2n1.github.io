---
title: "aio_error(2)"
name: "aio_error"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aio_error/"
description: "aio_error – retrieve error status of asynchronous I/O operation (REALTIME)"
---

<p><code>aio_error</code> – retrieve error status of asynchronous I/O operation (REALTIME)</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int
aio_error(const struct aiocb *iocb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aio_error</code>() system call returns the error status of the asynchronous I/O request associated with the structure pointed to by <var>iocb</var>.</p> <h2>RETURN VALUES</h2>
<p>If the asynchronous I/O request has completed successfully, <code>aio_error</code>() returns 0. If the request has not yet completed, <code>EINPROGRESS</code> is returned. If the request has completed unsuccessfully the error status is returned as described in <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), or <a href="/docs/linux/man/2-fsync/">fsync</a>(2). On failure, <code>aio_error</code>() returns <code>-1</code> and sets <code>errno</code> to indicate the error condition.</p> <h2>ERRORS</h2>
<p>The <code>aio_error</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>iocb</var> argument does not reference an outstanding asynchronous I/O request.</dd>
</dl> <h2>SEE ALSO</h2>
<p>aio_cancel(2), aio_read(2), aio_return(2), aio_suspend(2), aio_write(2), <a href="/docs/linux/man/2-fsync/">fsync</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), aio(4)</p> <h2>STANDARDS</h2>
<p>The <code>aio_error</code>() system call is expected to conform to the IEEE Std 1003.1 (“POSIX.1”) standard.</p> <h2>HISTORY</h2>
<p>The <code>aio_error</code>() system call first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Wes Peters &lt;<a href="mailto:wes@softweyr.com">wes@softweyr.com</a>&gt;.</p>
