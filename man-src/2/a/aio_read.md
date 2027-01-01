---
title: "aio_read(2)"
name: "aio_read"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aio_read/"
description: "aio_read – asynchronous read from a file (REALTIME)"
---

<p><code>aio_read</code> – asynchronous read from a file (REALTIME)</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int
aio_read(struct aiocb *iocb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aio_read</code>() system call allows the calling process to read <var>iocb-&gt;aio_nbytes</var> from the descriptor <var>iocb-&gt;aio_fildes</var> beginning at the offset <var>iocb-&gt;aio_offset</var> into the buffer pointed to by <var>iocb-&gt;aio_buf</var>. The call returns immediately after the read request has been enqueued to the descriptor; the read may or may not have completed at the time the call returns.</p>
<p>If _POSIX_PRIORITIZED_IO is defined, and the descriptor supports it, then the enqueued operation is submitted at a priority equal to that of the calling process minus <var>iocb-&gt;aio_reqprio</var>.</p>
<p>The <var>iocb-&gt;aio_lio_opcode</var> argument is ignored by the <code>aio_read</code>() system call.</p>
<p>The <var>iocb</var> pointer may be subsequently used as an argument to <code>aio_return</code>() and <code>aio_error</code>() in order to determine return or error status for the enqueued operation while it is in progress.</p>
<p>If the request could not be enqueued (generally due to invalid arguments), then the call returns without having enqueued the request.</p>
<p>If the request is successfully enqueued, the value of <var>iocb-&gt;aio_offset</var> can be modified during the request as context, so this value must not be referenced after the request is enqueued.</p>
<p>The <var>iocb-&gt;aio_sigevent</var> structure can be used to request notification of the operation's completion as described in aio(4).</p> <h2>RESTRICTIONS</h2>
<p>The Asynchronous I/O Control Block structure pointed to by <var>iocb</var> and the buffer that the <var>iocb-&gt;aio_buf</var> member of that structure references must remain valid until the operation has completed.</p>
<p>The asynchronous I/O control buffer <var>iocb</var> should be zeroed before the <code>aio_read</code>() call to avoid passing bogus context information to the kernel.</p>
<p>Modifications of the Asynchronous I/O Control Block structure or the buffer contents are not allowed while the request is queued.</p>
<p>If the file offset in <var>iocb-&gt;aio_offset</var> is past the offset maximum for <var>iocb-&gt;aio_fildes</var>, no I/O will occur.</p> <h2>RETURN VALUES</h2>
<p>The <code>aio_read</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>The <code>aio_read</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The request was not queued because of system resource limitations.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The asynchronous notification method in <var>iocb-&gt;aio_sigevent.sigev_notify</var> is invalid or not supported.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>Asynchronous read operations on the file descriptor <var>iocb-&gt;aio_fildes</var> are unsafe and unsafe asynchronous I/O operations are disabled.</dd>
</dl>
<p>The following conditions may be synchronously detected when the <code>aio_read</code>() system call is made, or asynchronously, at any time thereafter. If they are detected at call time, <code>aio_read</code>() returns -1 and sets <var>errno</var> appropriately; otherwise the <code>aio_return</code>() system call must be called, and will return -1, and <code>aio_error</code>() must be called to determine the actual value that would have been returned in <var>errno</var>.</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>iocb-&gt;aio_fildes</var> argument is invalid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The offset <var>iocb-&gt;aio_offset</var> is not valid, the priority specified by <var>iocb-&gt;aio_reqprio</var> is not a valid priority, or the number of bytes specified by <var>iocb-&gt;aio_nbytes</var> is not valid.</dd> 
<dt>[<code>EOVERFLOW</code>]</dt> 
<dd>The file is a regular file, <var>iocb-&gt;aio_nbytes</var> is greater than zero, the starting offset in <var>iocb-&gt;aio_offset</var> is before the end of the file, but is at or beyond the <var>iocb-&gt;aio_fildes</var> offset maximum.</dd>
</dl>
<p>If the request is successfully enqueued, but subsequently cancelled or an error occurs, the value returned by the <code>aio_return</code>() system call is per the <a href="/docs/linux/man/2-read/">read</a>(2) system call, and the value returned by the <code>aio_error</code>() system call is either one of the error returns from the <a href="/docs/linux/man/2-read/">read</a>(2) system call, or one of:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>iocb-&gt;aio_fildes</var> argument is invalid for reading.</dd> 
<dt>[<code>ECANCELED</code>]</dt> 
<dd>The request was explicitly cancelled via a call to <code>aio_cancel</code>().</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The offset <var>iocb-&gt;aio_offset</var> would be invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>aio_cancel(2), aio_error(2), aio_return(2), aio_suspend(2), aio_waitcomplete(2), aio_write(2), <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3), siginfo(3), aio(4)</p> <h2>STANDARDS</h2>
<p>The <code>aio_read</code>() system call is expected to conform to the IEEE Std 1003.1 (“POSIX.1”) standard.</p> <h2>HISTORY</h2>
<p>The <code>aio_read</code>() system call first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Terry Lambert &lt;<a href="mailto:terry@whistle.com">terry@whistle.com</a>&gt;.</p> <h2>BUGS</h2>
<p>Invalid information in <var>iocb-&gt;_aiocb_private</var> may confuse the kernel.</p>
