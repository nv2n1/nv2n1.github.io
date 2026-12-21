---

title: "aio_error(3)"
name: "aio_error"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aio_error/"
description: "aio_error – get error status of asynchronous I/O operation"
---

<p>aio_error – get error status of asynchronous I/O operation</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int aio_error(const struct aiocb *aiocbp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>aio_error</b>() function returns the error status for the asynchronous I/O request with control block pointed to by <i>aiocbp</i>. (See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7) for a description of the <i>aiocb</i> structure.)</p> <h2>RETURN VALUE</h2>
<p>This function returns one of the following:</p>
<dl> 
<dt><b>EINPROGRESS</b></dt> 
<dd>if the request has not been completed yet.</dd> 
<dt><b>ECANCELED</b></dt> 
<dd>if the request was canceled.</dd> 
<dt><b>0</b></dt> 
<dd>if the request completed successfully.</dd> 
<dt>&gt; <b>0</b></dt> 
<dd>A positive error number, if the asynchronous I/O operation failed. This is the same value that would have been stored in the <i>errno</i> variable in the case of a synchronous <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), or <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) call.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>aiocbp</i> does not point at a control block for an asynchronous I/O request of which the return status (see <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3)) has not been retrieved yet.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>aio_error</b>() is not implemented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aio_error ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
