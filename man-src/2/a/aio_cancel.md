---
title: "aio_cancel(2)"
name: "aio_cancel"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aio_cancel/"
description: "aio_cancel – cancel an outstanding asynchronous I/O operation (REALTIME)"
---

<p><code>aio_cancel</code> – cancel an outstanding asynchronous I/O operation (REALTIME)</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int
aio_cancel(int fildes, struct aiocb *iocb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aio_cancel</code>() system call cancels the outstanding asynchronous I/O request for the file descriptor specified in <var>fildes</var>. If <var>iocb</var> is specified, only that specific asynchronous I/O request is cancelled.</p>
<p>Normal asynchronous notification occurs for cancelled requests. Requests complete with an error result of <code>ECANCELED</code>.</p> <h2>RESTRICTIONS</h2>
<p>The <code>aio_cancel</code>() system call does not cancel asynchronous I/O requests for raw disk devices. The <code>aio_cancel</code>() system call will always return <code>AIO_NOTCANCELED</code> for file descriptors associated with raw disk devices.</p> <h2>RETURN VALUES</h2>
<p>The <code>aio_cancel</code>() system call returns -1 to indicate an error, or one of the following:</p>
<dl> 
<dt>[<code>AIO_CANCELED</code>]</dt> 
<dd>All outstanding requests meeting the criteria specified were cancelled.</dd> 
<dt>[<code>AIO_NOTCANCELED</code>]</dt> 
<dd>Some requests were not cancelled, status for the requests should be checked with aio_error(2).</dd> 
<dt>[<code>AIO_ALLDONE</code>]</dt> 
<dd>All of the requests meeting the criteria have finished.</dd>
</dl> <h2>ERRORS</h2>
<p>An error return from <code>aio_cancel</code>() indicates:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fildes</var> argument is an invalid file descriptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p>aio_error(2), aio_read(2), aio_return(2), aio_suspend(2), aio_write(2), aio(4)</p> <h2>STANDARDS</h2>
<p>The <code>aio_cancel</code>() system call is expected to conform to the IEEE Std 1003.1 (“POSIX.1”) standard.</p> <h2>HISTORY</h2>
<p>The <code>aio_cancel</code>() system call first appeared in FreeBSD 3.0. The first functional implementation of <code>aio_cancel</code>() appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>This manual page was originally written by Wes Peters &lt;<a href="mailto:wes@softweyr.com">wes@softweyr.com</a>&gt;. Christopher M Sedore &lt;<a href="mailto:cmsedore@maxwell.syr.edu">cmsedore@maxwell.syr.edu</a>&gt; updated it when <code>aio_cancel</code>() was implemented for FreeBSD 4.0.</p>
