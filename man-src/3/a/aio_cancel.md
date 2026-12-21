---

title: "aio_cancel(3)"
name: "aio_cancel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aio_cancel/"
description: "aio_cancel – cancel an outstanding asynchronous I/O request"
---

<p>aio_cancel – cancel an outstanding asynchronous I/O request</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int aio_cancel(int fd, struct aiocb *aiocbp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>aio_cancel</b>() function attempts to cancel outstanding asynchronous I/O requests for the file descriptor <i>fd</i>. If <i>aiocbp</i> is NULL, all such requests are canceled. Otherwise, only the request described by the control block pointed to by <i>aiocbp</i> is canceled. (See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7) for a description of the <i>aiocb</i> structure.)</p>
<p>Normal asynchronous notification occurs for canceled requests (see <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7) and <b>sigevent</b>(3type)). The request return status (<b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3)) is set to -1, and the request error status (<b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3)) is set to <b>ECANCELED</b>. The control block of requests that cannot be canceled is not changed.</p>
<p>If the request could not be canceled, then it will terminate in the usual way after performing the I/O operation. (In this case, <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3) will return the status <b>EINPROGRESSS</b>.)</p>
<p>If <i>aiocbp</i> is not NULL, and <i>fd</i> differs from the file descriptor with which the asynchronous operation was initiated, unspecified results occur.</p>
<p>Which operations are cancelable is implementation-defined.</p> <h2>RETURN VALUE</h2>
<p>The <b>aio_cancel</b>() function returns one of the following values:</p>
<dl> 
<dt><b>AIO_CANCELED</b></dt> 
<dd>All requests were successfully canceled.</dd> 
<dt><b>AIO_NOTCANCELED</b></dt> 
<dd>At least one of the requests specified was not canceled because it was in progress. In this case, one may check the status of individual requests using <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3).</dd> 
<dt><b>AIO_ALLDONE</b></dt> 
<dd>All requests had already been completed before the call.</dd> 
<dt>-1</dt> 
<dd>An error occurred. The error can be found by inspecting <i>errno</i>.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>aio_cancel</b>() is not implemented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aio_cancel ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
