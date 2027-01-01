---
title: "aio_suspend(2)"
name: "aio_suspend"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aio_suspend/"
description: "aio_suspend – suspend until asynchronous I/O operations or timeout complete (REALTIME)"
---

<p><code>aio_suspend</code> – suspend until asynchronous I/O operations or timeout complete (REALTIME)</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int
aio_suspend(const struct aiocb *const iocbs[], int niocb, const struct timespec *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aio_suspend</code>() system call suspends the calling process until at least one of the specified asynchronous I/O requests have completed, a signal is delivered, or the <var>timeout</var> has passed.</p>
<p>The <var>iocbs</var> argument is an array of <var>niocb</var> pointers to asynchronous I/O requests. Array members containing null pointers will be silently ignored.</p>
<p>If <var>timeout</var> is not a null pointer, it specifies a maximum interval to suspend. If <var>timeout</var> is a null pointer, the suspend blocks indefinitely. To effect a poll, the <var>timeout</var> should point to a zero-value timespec structure.</p> <h2>RETURN VALUES</h2>
<p>If one or more of the specified asynchronous I/O requests have completed, <code>aio_suspend</code>() returns 0. Otherwise it returns -1 and sets <var>errno</var> to indicate the error, as enumerated below.</p> <h2>ERRORS</h2>
<p>The <code>aio_suspend</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>the <var>timeout</var> expired before any I/O requests completed.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>iocbs</var> argument contains more asynchronous I/O requests than the <var>vfs.aio.max_aio_queue_per_proc</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable, or at least one of the requests is not valid.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>the suspend was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>aio_cancel(2), aio_error(2), aio_return(2), aio_waitcomplete(2), aio_write(2), aio(4)</p> <h2>STANDARDS</h2>
<p>The <code>aio_suspend</code>() system call is expected to conform to the IEEE Std 1003.1 (“POSIX.1”) standard.</p> <h2>HISTORY</h2>
<p>The <code>aio_suspend</code>() system call first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Wes Peters &lt;<a href="mailto:wes@softweyr.com">wes@softweyr.com</a>&gt;.</p>
