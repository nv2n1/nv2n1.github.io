---

title: "lio_listio(3)"
name: "lio_listio"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lio_listio/"
description: "lio_listio – initiate a list of I/O requests"
---

<p>lio_listio – initiate a list of I/O requests</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int lio_listio(int n;
               int mode,
               struct aiocb *restrict const aiocb_list[restrict n],
               int n, struct sigevent *restrict sevp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lio_listio</b>() function initiates the list of I/O operations described by the array <i>aiocb_list</i>.</p>
<p>The <i>mode</i> operation has one of the following values:</p>
<dl> 
<dt><b>LIO_WAIT</b></dt> 
<dd>The call blocks until all operations are complete. The <i>sevp</i> argument is ignored.</dd> 
<dt><b>LIO_NOWAIT</b></dt> 
<dd>The I/O operations are queued for processing and the call returns immediately. When all of the I/O operations complete, asynchronous notification occurs, as specified by the <i>sevp</i> argument; see <b>sigevent</b>(3type) for details. If <i>sevp</i> is NULL, no asynchronous notification occurs.</dd>
</dl>
<p>The <i>aiocb_list</i> argument is an array of pointers to <i>aiocb</i> structures that describe I/O operations. These operations are executed in an unspecified order. The <i>n</i> argument specifies the size of the array <i>aiocb_list</i>. Null pointers in <i>aiocb_list</i> are ignored.</p>
<p>In each control block in <i>aiocb_list</i>, the <i>aio_lio_opcode</i> field specifies the I/O operation to be initiated, as follows:</p>
<dl> 
<dt><b>LIO_READ</b></dt> 
<dd>Initiate a read operation. The operation is queued as for a call to <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3) specifying this control block.</dd> 
<dt><b>LIO_WRITE</b></dt> 
<dd>Initiate a write operation. The operation is queued as for a call to <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3) specifying this control block.</dd> 
<dt><b>LIO_NOP</b></dt> 
<dd>Ignore this control block.</dd>
</dl>
<p>The remaining fields in each control block have the same meanings as for <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3) and <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3). The <i>aio_sigevent</i> fields of each control block can be used to specify notifications for the individual I/O operations (see <b><a href="/docs/linux/man/7-sigevent/">sigevent</a></b>(7)).</p> <h2>RETURN VALUE</h2>
<p>If <i>mode</i> is <b>LIO_NOWAIT</b>, <b>lio_listio</b>() returns 0 if all I/O operations are successfully queued. Otherwise, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>If <i>mode</i> is <b>LIO_WAIT</b>, <b>lio_listio</b>() returns 0 when all of the I/O operations have completed successfully. Otherwise, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The return status from <b>lio_listio</b>() provides information only about the call itself, not about the individual I/O operations. One or more of the I/O operations may fail, but this does not prevent other operations completing. The status of individual I/O operations in <i>aiocb_list</i> can be determined using <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3). When an operation has completed, its return status can be obtained using <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3). Individual I/O operations can fail for the reasons described in <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3) and <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3).</p> <h2>ERRORS</h2>
<p>The <b>lio_listio</b>() function may fail for the following reasons:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Out of resources.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The number of I/O operations specified by <i>n</i> would cause the limit <b>AIO_MAX</b> to be exceeded.</dd> 
<dt><b>EINTR</b></dt> 
<dd><i>mode</i> was <b>LIO_WAIT</b> and a signal was caught before all I/O operations completed; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7). (This may even be one of the signals used for asynchronous I/O completion notification.)</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is invalid, or <i>n</i> exceeds the limit <b>AIO_LISTIO_MAX</b>.</dd> 
<dt><b>EIO</b></dt> 
<dd>One of more of the operations specified by <i>aiocb_list</i> failed. The application can check the status of each operation using <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3).</dd>
</dl>
<p>If <b>lio_listio</b>() fails with the error <b>EAGAIN</b>, <b>EINTR</b>, or <b>EIO</b>, then some of the operations in <i>aiocb_list</i> may have been initiated. If <b>lio_listio</b>() fails for any other reason, then none of the I/O operations has been initiated.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>lio_listio ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>It is a good idea to zero out the control blocks before use. The control blocks must not be changed while the I/O operations are in progress. The buffer areas being read into or written from must not be accessed during the operations or undefined results may occur. The memory areas involved must remain valid.</p>
<p>Simultaneous I/O operations specifying the same <i>aiocb</i> structure produce undefined results.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
