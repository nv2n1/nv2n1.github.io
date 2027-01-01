---
title: "aio_fsync(2)"
name: "aio_fsync"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aio_fsync/"
description: "aio_fsync – asynchronous file synchronization (REALTIME)"
---

<p><code>aio_fsync</code> – asynchronous file synchronization (REALTIME)</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int
aio_fsync(int op, struct aiocb *iocb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aio_fsync</code>() system call allows the calling process to move all modified data associated with the descriptor <var>iocb-&gt;aio_fildes</var> to a permanent storage device. The call returns immediately after the synchronization request has been enqueued to the descriptor; the synchronization may or may not have completed at the time the call returns.</p>
<p>The <var>op</var> argument can only be set to <code>O_SYNC</code> to cause all currently queued I/O operations to be completed as if by a call to <a href="/docs/linux/man/2-fsync/">fsync</a>(2).</p>
<p>If _POSIX_PRIORITIZED_IO is defined, and the descriptor supports it, then the enqueued operation is submitted at a priority equal to that of the calling process minus <var>iocb-&gt;aio_reqprio</var>.</p>
<p>The <var>iocb</var> pointer may be subsequently used as an argument to <code>aio_return</code>() and <code>aio_error</code>() in order to determine return or error status for the enqueued operation while it is in progress.</p>
<p>If the request could not be enqueued (generally due to invalid arguments), the call returns without having enqueued the request.</p>
<p>The <var>iocb-&gt;aio_sigevent</var> structure can be used to request notification of the operation's completion as described in aio(4).</p> <h2>RESTRICTIONS</h2>
<p>The Asynchronous I/O Control Block structure pointed to by <var>iocb</var> must remain valid until the operation has completed.</p>
<p>The asynchronous I/O control buffer <var>iocb</var> should be zeroed before the <code>aio_fsync</code>() call to avoid passing bogus context information to the kernel.</p>
<p>Modification of the Asynchronous I/O Control Block structure is not allowed while the request is queued.</p> <h2>RETURN VALUES</h2>
<p>The <code>aio_fsync</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>aio_fsync</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The request was not queued because of system resource limitations.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The asynchronous notification method in <var>iocb-&gt;aio_sigevent.sigev_notify</var> is invalid or not supported.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>Asynchronous file synchronization operations on the file descriptor <var>iocb-&gt;aio_fildes</var> are unsafe and unsafe asynchronous I/O operations are disabled.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A value of the <var>op</var> argument is not set to <code>O_SYNC</code>.</dd>
</dl>
<p>The following conditions may be synchronously detected when the <code>aio_fsync</code>() system call is made, or asynchronously, at any time thereafter. If they are detected at call time, <code>aio_fsync</code>() returns -1 and sets <var>errno</var> appropriately; otherwise the <code>aio_return</code>() system call must be called, and will return -1, and <code>aio_error</code>() must be called to determine the actual value that would have been returned in <var>errno</var>.</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>iocb-&gt;aio_fildes</var> argument is not a valid descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>This implementation does not support synchronized I/O for this file.</dd>
</dl>
<p>If the request is successfully enqueued, but subsequently cancelled or an error occurs, the value returned by the <code>aio_return</code>() system call is per the <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) system calls, and the value returned by the <code>aio_error</code>() system call is one of the error returns from the <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-write/">write</a>(2) system calls.</p> <h2>SEE ALSO</h2>
<p>aio_cancel(2), aio_error(2), aio_read(2), aio_return(2), aio_suspend(2), aio_waitcomplete(2), aio_write(2), <a href="/docs/linux/man/2-fsync/">fsync</a>(2), <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3), siginfo(3), aio(4)</p> <h2>STANDARDS</h2>
<p>The <code>aio_fsync</code>() system call is expected to conform to the IEEE Std 1003.1 (“POSIX.1”) standard.</p> <h2>HISTORY</h2>
<p>The <code>aio_fsync</code>() system call first appeared in FreeBSD 7.0.</p>
