---
title: "aio_mlock(2)"
name: "aio_mlock"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aio_mlock/"
description: "aio_mlock – asynchronous mlock(2) operation"
---

<p><code>aio_mlock</code> – asynchronous <a href="/docs/linux/man/2-mlock/">mlock</a>(2) operation</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int
aio_mlock(struct aiocb *iocb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aio_mlock</code>() system call allows the calling process to lock into memory the physical pages associated with the virtual address range starting at <var>iocb-&gt;aio_buf</var> for <var>iocb-&gt;aio_nbytes</var> bytes. The call returns immediately after the locking request has been enqueued; the operation may or may not have completed at the time the call returns.</p>
<p>The <var>iocb</var> pointer may be subsequently used as an argument to <code>aio_return</code>() and <code>aio_error</code>() in order to determine return or error status for the enqueued operation while it is in progress.</p>
<p>If the request could not be enqueued (generally due to aio(4) limits), then the call returns without having enqueued the request.</p>
<p>The <var>iocb-&gt;aio_sigevent</var> structure can be used to request notification of the operation's completion as described in aio(4).</p> <h2>RESTRICTIONS</h2>
<p>The Asynchronous I/O Control Block structure pointed to by <var>iocb</var> and the buffer that the <var>iocb-&gt;aio_buf</var> member of that structure references must remain valid until the operation has completed.</p>
<p>The asynchronous I/O control buffer <var>iocb</var> should be zeroed before the <code>aio_mlock</code>() call to avoid passing bogus context information to the kernel.</p>
<p>Modifications of the Asynchronous I/O Control Block structure or the memory mapping described by the virtual address range are not allowed while the request is queued.</p> <h2>RETURN VALUES</h2>
<p>The <code>aio_mlock</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>aio_mlock</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The request was not queued because of system resource limitations.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The asynchronous notification method in <var>iocb-&gt;aio_sigevent.sigev_notify</var> is invalid or not supported.</dd>
</dl>
<p>If the request is successfully enqueued, but subsequently cancelled or an error occurs, the value returned by the <code>aio_return</code>() system call is per the <a href="/docs/linux/man/2-mlock/">mlock</a>(2) system call, and the value returned by the <code>aio_error</code>() system call is one of the error returns from the <a href="/docs/linux/man/2-mlock/">mlock</a>(2) system call, or <code>ECANCELED</code> if the request was explicitly cancelled via a call to <code>aio_cancel</code>().</p> <h2>SEE ALSO</h2>
<p>aio_cancel(2), aio_error(2), aio_return(2), <a href="/docs/linux/man/2-mlock/">mlock</a>(2), <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3), aio(4)</p> <h2>PORTABILITY</h2>
<p>The <code>aio_mlock</code>() system call is a FreeBSD extension, and should not be used in portable code.</p> <h2>HISTORY</h2>
<p>The <code>aio_mlock</code>() system call first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The system call was introduced by Gleb Smirnoff &lt;<a href="mailto:glebius@FreeBSD.org">glebius@FreeBSD.org</a>&gt;.</p>
