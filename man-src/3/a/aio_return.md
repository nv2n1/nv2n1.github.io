---

title: "aio_return(3)"
name: "aio_return"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aio_return/"
description: "aio_return – get return status of asynchronous I/O operation"
---

<p>aio_return – get return status of asynchronous I/O operation</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
ssize_t aio_return(struct aiocb *aiocbp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>aio_return</b>() function returns the final return status for the asynchronous I/O request with control block pointed to by <i>aiocbp</i>. (See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7) for a description of the <i>aiocb</i> structure.)</p>
<p>This function should be called only once for any given request, after <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3) returns something other than <b>EINPROGRESS</b>.</p> <h2>RETURN VALUE</h2>
<p>If the asynchronous I/O operation has completed, this function returns the value that would have been returned in case of a synchronous <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), or <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2), call. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>If the asynchronous I/O operation has not yet completed, the return value and effect of <b>aio_return</b>() are undefined.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>aiocbp</i> does not point at a control block for an asynchronous I/O request of which the return status has not been retrieved yet.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>aio_return</b>() is not implemented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aio_return ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
