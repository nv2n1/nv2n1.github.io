---
title: "aio(4)"
name: "aio"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aio/"
description: "aio – asynchronous I/O"
---

<p><code>aio</code> – asynchronous I/O</p> <h2>DESCRIPTION</h2>
<p>The <code>aio</code> facility provides system calls for asynchronous I/O. Asynchronous I/O operations are not completed synchronously by the calling thread. Instead, the calling thread invokes one system call to request an asynchronous I/O operation. The status of a completed request is retrieved later via a separate system call.</p>
<p>Asynchronous I/O operations on some file descriptor types may block an AIO daemon indefinitely resulting in process and/or system hangs. Operations on these file descriptor types are considered “unsafe” and disabled by default. They can be enabled by setting the <var>vfs.aio.enable_unsafe</var> sysctl node to a non-zero value.</p>
<p>Asynchronous I/O operations on sockets, raw disk devices, and regular files on local filesystems do not block indefinitely and are always enabled.</p>
<p>The <code>aio</code> facility uses kernel processes (also known as AIO daemons) to service most asynchronous I/O requests. These processes are grouped into pools containing a variable number of processes. Each pool will add or remove processes to the pool based on load. Pools can be configured by sysctl nodes that define the minimum and maximum number of processes as well as the amount of time an idle process will wait before exiting.</p>
<p>One pool of AIO daemons is used to service asynchronous I/O requests for sockets. These processes are named “soaiod&lt;N&gt;”. The following sysctl nodes are used with this pool:</p>
<dl> 
<dt><var>kern.ipc.aio.num_procs</var></dt> 
<dd>The current number of processes in the pool.</dd> 
<dt><var>kern.ipc.aio.target_procs</var></dt> 
<dd>The minimum number of processes that should be present in the pool.</dd> 
<dt><var>kern.ipc.aio.max_procs</var></dt> 
<dd>The maximum number of processes permitted in the pool.</dd> 
<dt><var>kern.ipc.aio.lifetime</var></dt> 
<dd>The amount of time a process is permitted to idle in clock ticks. If a process is idle for this amount of time and there are more processes in the pool than the target minimum, the process will exit.</dd>
</dl>
<p>A second pool of AIO daemons is used to service all other asynchronous I/O requests except for I/O requests to raw disks. These processes are named “aiod&lt;N&gt;”. The following sysctl nodes are used with this pool:</p>
<dl> 
<dt><var>vfs.aio.num_aio_procs</var></dt> 
<dd>The current number of processes in the pool.</dd> 
<dt><var>vfs.aio.target_aio_procs</var></dt> 
<dd>The minimum number of processes that should be present in the pool.</dd> 
<dt><var>vfs.aio.max_aio_procs</var></dt> 
<dd>The maximum number of processes permitted in the pool.</dd> 
<dt><var>vfs.aio.aiod_lifetime</var></dt> 
<dd>The amount of time a process is permitted to idle in clock ticks. If a process is idle for this amount of time and there are more processes in the pool than the target minimum, the process will exit.</dd>
</dl>
<p>Asynchronous I/O requests for raw disks are queued directly to the disk device layer after temporarily wiring the user pages associated with the request. These requests are not serviced by any of the AIO daemon pools.</p>
<p>Several limits on the number of asynchronous I/O requests are imposed both system-wide and per-process. These limits are configured via the following sysctls:</p>
<dl> 
<dt><var>vfs.aio.max_buf_aio</var></dt> 
<dd>The maximum number of queued asynchronous I/O requests for raw disks permitted for a single process. Asynchronous I/O requests that have completed but whose status has not been retrieved via <a href="/docs/linux/man/2-aio_return/">aio_return</a>(2) or <a href="/docs/linux/man/2-aio_waitcomplete/">aio_waitcomplete</a>(2) are not counted against this limit.</dd> 
<dt><var>vfs.aio.num_buf_aio</var></dt> 
<dd>The number of queued asynchronous I/O requests for raw disks system-wide.</dd> 
<dt><var>vfs.aio.max_aio_queue_per_proc</var></dt> 
<dd>The maximum number of asynchronous I/O requests for a single process serviced concurrently by the default AIO daemon pool.</dd> 
<dt><var>vfs.aio.max_aio_per_proc</var></dt> 
<dd>The maximum number of outstanding asynchronous I/O requests permitted for a single process. This includes requests that have not been serviced, requests currently being serviced, and requests that have completed but whose status has not been retrieved via <a href="/docs/linux/man/2-aio_return/">aio_return</a>(2) or <a href="/docs/linux/man/2-aio_waitcomplete/">aio_waitcomplete</a>(2).</dd> 
<dt><var>vfs.aio.num_queue_count</var></dt> 
<dd>The number of outstanding asynchronous I/O requests system-wide.</dd> 
<dt><var>vfs.aio.max_aio_queue</var></dt> 
<dd>The maximum number of outstanding asynchronous I/O requests permitted system-wide.</dd>
</dl>
<p>Asynchronous I/O control buffers should be zeroed before initializing individual fields. This ensures all fields are initialized.</p>
<p>All asynchronous I/O control buffers contain a <var>sigevent</var> structure in the <var>aio_sigevent</var> field which can be used to request notification when an operation completes.</p>
<p>For <code>SIGEV_KEVENT</code> notifications, the <var>sigevent</var>'s <var>sigev_notify_kqueue</var> field should contain the descriptor of the kqueue that the event should be attached to, its <var>sigev_notify_kevent_flags</var> field may contain <code>EV_ONESHOT</code>, <code>EV_CLEAR</code>, <code>and/or</code> <code>EV_DISPATCH</code>, <code>and its</code> <var>sigev_notify</var> field should be set to <code>SIGEV_KEVENT</code>. The posted kevent will contain:</p>
<table> <tr> <td><b>Member</b></td> <td><b>Value</b></td> </tr> <tr> <td><var>ident</var></td> <td>asynchronous I/O control buffer pointer</td> </tr> <tr> <td><var>filter</var></td> <td><code>EVFILT_AIO</code></td> </tr> <tr> <td><var>flags</var></td> <td><code>EV_EOF</code></td> </tr> <tr> <td><var>udata</var></td> <td>value stored in <var>aio_sigevent.sigev_value</var></td> </tr>
</table>
<p>For <code>SIGEV_SIGNO</code> and <code>SIGEV_THREAD_ID</code> notifications, the information for the queued signal will include <code>SI_ASYNCIO</code> in the <var>si_code</var> field and the value stored in <var>sigevent.sigev_value</var> in the <var>si_value</var> field.</p>
<p>For <code>SIGEV_THREAD</code> notifications, the value stored in <var>aio_sigevent.sigev_value</var> is passed to the <var>aio_sigevent.sigev_notify_function</var> as described in <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-aio_cancel/">aio_cancel</a>(2), <a href="/docs/linux/man/2-aio_error/">aio_error</a>(2), <a href="/docs/linux/man/2-aio_read/">aio_read</a>(2), <a href="/docs/linux/man/2-aio_return/">aio_return</a>(2), <a href="/docs/linux/man/2-aio_suspend/">aio_suspend</a>(2), <a href="/docs/linux/man/2-aio_waitcomplete/">aio_waitcomplete</a>(2), <a href="/docs/linux/man/2-aio_write/">aio_write</a>(2), <a href="/docs/linux/man/2-lio_listio/">lio_listio</a>(2), <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>aio</code> facility appeared as a kernel option in FreeBSD 3.0. The <code>aio</code> kernel module appeared in FreeBSD 5.0. The <code>aio</code> facility was integrated into all kernels in FreeBSD 11.0.</p>
