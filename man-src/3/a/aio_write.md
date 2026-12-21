---

title: "aio_write(3)"
name: "aio_write"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aio_write/"
description: "aio_write – asynchronous write"
---

<p>aio_write – asynchronous write</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int aio_write(struct aiocb *aiocbp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>aio_write</b>() function queues the I/O request described by the buffer pointed to by <i>aiocbp</i>. This function is the asynchronous analog of <b><a href="/docs/linux/man/2-write/">write</a></b>(2). The arguments of the call</p>

<pre>write(fd, buf, count)
</pre><p>correspond (in order) to the fields <i>aio_fildes</i>, <i>aio_buf</i>, and <i>aio_nbytes</i> of the structure pointed to by <i>aiocbp</i>. (See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7) for a description of the <i>aiocb</i> structure.)</p>
<p>If <b>O_APPEND</b> is not set, the data is written starting at the absolute position <i>aiocbp-&gt;aio_offset</i>, regardless of the file offset. If <b>O_APPEND</b> is set, data is written at the end of the file in the same order as <b>aio_write</b>() calls are made. After the call, the value of the file offset is unspecified.</p>
<p>The &quot;asynchronous&quot; means that this call returns as soon as the request has been enqueued; the write may or may not have completed when the call returns. One tests for completion using <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3). The return status of a completed I/O operation can be obtained <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3). Asynchronous notification of I/O completion can be obtained by setting <i>aiocbp-&gt;aio_sigevent</i> appropriately; see <b>sigevent</b>(3type) for details.</p>
<p>If <b>_POSIX_PRIORITIZED_IO</b> is defined, and this file supports it, then the asynchronous operation is submitted at a priority equal to that of the calling process minus <i>aiocbp-&gt;aio_reqprio</i>.</p>
<p>The field <i>aiocbp-&gt;aio_lio_opcode</i> is ignored.</p>
<p>No data is written to a regular file beyond its maximum offset.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, the request is not enqueued, -1 is returned, and <i>errno</i> is set to indicate the error. If an error is detected only later, it will be reported via <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3) (returns status -1) and <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3) (error status—whatever one would have gotten in <i>errno</i>, such as <b>EBADF</b>).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Out of resources.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>aio_fildes</i> is not a valid file descriptor open for writing.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>The file is a regular file, we want to write at least one byte, but the starting position is at or beyond the maximum offset for this file.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more of <i>aio_offset</i>, <i>aio_reqprio</i>, <i>aio_nbytes</i> are invalid.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>aio_write</b>() is not implemented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aio_write ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>It is a good idea to zero out the control block before use. The control block must not be changed while the write operation is in progress. The buffer area being written out must not be accessed during the operation or undefined results may occur. The memory areas involved must remain valid.</p>
<p>Simultaneous I/O operations specifying the same <i>aiocb</i> structure produce undefined results.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
