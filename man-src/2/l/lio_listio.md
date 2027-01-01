---
title: "lio_listio(2)"
name: "lio_listio"
section: "2"
letter: "l"
url: "/docs/linux/man/2-lio_listio/"
description: "lio_listio – list directed I/O (REALTIME)"
---

<p><code>lio_listio</code> – list directed I/O (REALTIME)</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
int
lio_listio(int mode, struct aiocb * const list[], int nent, struct sigevent *sig);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>lio_listio</code>() function initiates a list of I/O requests with a single function call. The <var>list</var> argument is an array of pointers to <var>aiocb</var> structures describing each operation to perform, with <var>nent</var> elements. <code>NULL</code> elements are ignored.</p>
<p>The <var>aio_lio_opcode</var> field of each <var>aiocb</var> specifies the operation to be performed. The following operations are supported:</p>
<dl> 
<dt><code>LIO_READ</code></dt> 
<dd>Read data as if by a call to aio_read(2).</dd> 
<dt><code>LIO_NOP</code></dt> 
<dd>No operation.</dd> 
<dt><code>LIO_WRITE</code></dt> 
<dd>Write data as if by a call to aio_write(2).</dd>
</dl>
<p>If the <var>mode</var> argument is <code>LIO_WAIT</code>, <code>lio_listio</code>() does not return until all the requested operations have been completed. If <var>mode</var> is <code>LIO_NOWAIT</code>, <var>sig</var> can be used to request asynchronous notification when all operations have completed. If <var>sig</var> is <code>NULL</code>, no notification is sent.</p>
<p>For <code>SIGEV_KEVENT</code> notifications, the posted kevent will contain:</p>
<table> <tr> <td><b>Member</b></td> <td><b>Value</b></td> </tr> <tr> <td><var>ident</var></td> <td><var>list</var></td> </tr> <tr> <td><var>filter</var></td> <td><code>EVFILT_LIO</code></td> </tr> <tr> <td><var>udata</var></td> <td>value stored in <var>sig-&gt;sigev_value</var></td> </tr>
</table>
<p>For <code>SIGEV_SIGNO</code> and <code>SIGEV_THREAD_ID</code> notifications, the information for the queued signal will include <code>SI_ASYNCIO</code> in the <var>si_code</var> field and the value stored in <var>sig-&gt;sigev_value</var> in the <var>si_value</var> field.</p>
<p>For <code>SIGEV_THREAD</code> notifications, the value stored in <var>sig-&gt;sigev_value</var> is passed to the <var>sig-&gt;sigev_notify_function</var> as described in <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3).</p>
<p>The order in which the requests are carried out is not specified; in particular, there is no guarantee that they will be executed in the order 0, 1, ..., <var>nent</var>-1.</p> <h2>RETURN VALUES</h2>
<p>If <var>mode</var> is <code>LIO_WAIT</code>, the <code>lio_listio</code>() function returns 0 if the operations completed successfully, otherwise -1.</p>
<p>If <var>mode</var> is <code>LIO_NOWAIT</code>, the <code>lio_listio</code>() function returns 0 if the operations are successfully queued, otherwise -1.</p> <h2>ERRORS</h2>
<p>The <code>lio_listio</code>() function will fail if:</p>
<dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>There are not enough resources to enqueue the requests.</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The request would cause the system-wide limit <code>{AIO_MAX}</code> to be exceeded.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>mode</var> argument is neither <code>LIO_WAIT</code> nor <code>LIO_NOWAIT</code>, or <var>nent</var> is greater than <code>{AIO_LISTIO_MAX}</code>.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The asynchronous notification method in <var>sig-&gt;sigev_notify</var> is invalid or not supported.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>A signal interrupted the system call before it could be completed.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>One or more requests failed.</dd>
</dl>
<p>In addition, the <code>lio_listio</code>() function may fail for any of the reasons listed for aio_read(2) and aio_write(2).</p>
<p>If <code>lio_listio</code>() succeeds, or fails with an error code of <code>EAGAIN</code>, <code>EINTR</code>, or <code>EIO</code>, some of the requests may have been initiated. The caller should check the error status of each <var>aiocb</var> structure individually by calling aio_error(2).</p> <h2>SEE ALSO</h2>
<p>aio_error(2), aio_read(2), aio_write(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3), siginfo(3), aio(4)</p> <h2>STANDARDS</h2>
<p>The <code>lio_listio</code>() function is expected to conform to IEEE Std 1003.1-2001 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>lio_listio</code>() system call first appeared in FreeBSD 3.0.</p>
