---

title: "aio_suspend(3)"
name: "aio_suspend"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aio_suspend/"
description: "aio_suspend – wait for asynchronous I/O operation or timeout"
---

<p>aio_suspend – wait for asynchronous I/O operation or timeout</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int aio_suspend(int n;
                const struct aiocb *const aiocb_list[n], int n,
                const struct timespec *restrict timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>aio_suspend</b>() function suspends the calling thread until one of the following occurs:</p>
<dl> 
<dt>•</dt> 
<dd>One or more of the asynchronous I/O requests in the list <i>aiocb_list</i> has completed.</dd> 
<dt>•</dt> 
<dd>A signal is delivered.</dd> 
<dt>•</dt> 
<dd><i>timeout</i> is not NULL and the specified time interval has passed. (For details of the <i>timespec</i> structure, see <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2).)</dd>
</dl>
<p>The <i>n</i> argument specifies the number of items in <i>aiocb_list</i>. Each item in the list pointed to by <i>aiocb_list</i> must be either NULL (and then is ignored), or a pointer to a control block on which I/O was initiated using <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), or <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3). (See <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7) for a description of the <i>aiocb</i> structure.)</p>
<p>If <b>CLOCK_MONOTONIC</b> is supported, this clock is used to measure the timeout interval (see <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)).</p> <h2>RETURN VALUE</h2>
<p>If this function returns after completion of one of the I/O requests specified in <i>aiocb_list</i>, 0 is returned. Otherwise, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The call timed out before any of the indicated operations had completed.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was ended by signal (possibly the completion signal of one of the operations we were waiting for); see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>aio_suspend</b>() is not implemented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aio_suspend ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p>
<p>POSIX doesn't specify the parameters to be <i>restrict</i>; that is specific to glibc.</p> <h2>NOTES</h2>
<p>One can achieve polling by using a non-NULL <i>timeout</i> that specifies a zero time interval.</p>
<p>If one or more of the asynchronous I/O operations specified in <i>aiocb_list</i> has already completed at the time of the call to <b>aio_suspend</b>(), then the call returns immediately.</p>
<p>To determine which I/O operations have completed after a successful return from <b>aio_suspend</b>(), use <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3) to scan the list of <i>aiocb</i> structures pointed to by <i>aiocb_list</i>.</p> <h2>BUGS</h2>
<p>The glibc implementation of <b>aio_suspend</b>() is not async-signal-safe, in violation of the requirements of POSIX.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
