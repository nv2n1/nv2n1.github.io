---

title: "aio_fsync(3)"
name: "aio_fsync"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aio_fsync/"
description: "aio_fsync – asynchronous file synchronization"
---

<p>aio_fsync – asynchronous file synchronization</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int aio_fsync(int op, struct aiocb *aiocbp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>aio_fsync</b>() function does a sync on all outstanding asynchronous I/O operations associated with <i>aiocbp-&gt;aio_fildes</i>. (See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7) for a description of the <i>aiocb</i> structure.)</p>
<p>More precisely, if <i>op</i> is <b>O_SYNC</b>, then all currently queued I/O operations shall be completed as if by a call of <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), and if <i>op</i> is <b>O_DSYNC</b>, this call is the asynchronous analog of <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2).</p>
<p>Note that this is a request only; it does not wait for I/O completion.</p>
<p>Apart from <i>aio_fildes</i>, the only field in the structure pointed to by <i>aiocbp</i> that is used by this call is the <i>aio_sigevent</i> field (a <i>sigevent</i> structure, described in <b>sigevent</b>(3type)), which indicates the desired type of asynchronous notification at completion. All other fields are ignored.</p> <h2>RETURN VALUE</h2>
<p>On success (the sync request was successfully queued) this function returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Out of resources.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>aio_fildes</i> is not a valid file descriptor open for writing.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Synchronized I/O is not supported for this file, or <i>op</i> is not <b>O_SYNC</b> or <b>O_DSYNC</b>.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>aio_fsync</b>() is not implemented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aio_fsync ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7), <b>sigevent</b>(3type)</p>
