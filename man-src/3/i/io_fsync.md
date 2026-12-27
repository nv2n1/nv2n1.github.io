---
title: "io_fsync(3)"
name: "io_fsync"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_fsync/"
description: "io_fsync – Synchronize a file's complete in-core state with that on disk"
---

<p>io_fsync – Synchronize a file's complete in-core state with that on disk</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
int io_fsync(io_context_t ctx, struct iocb *iocb, io_callback_t cb, int fd);
struct iocb {
	void		*data;
	unsigned	key;
	short		aio_lio_opcode;
	short		aio_reqprio;
	int		aio_fildes;
};
typedef void (*io_callback_t)(io_context_t ctx, struct iocb *iocb, long res, long res2);</code></pre><h2>DESCRIPTION</h2>
<p>When dealing with asynchronous operations it is sometimes necessary to get into a consistent state. This would mean for AIO that one wants to know whether a certain request or a group of request were processed. This could be done by waiting for the notification sent by the system after the operation terminated, but this sometimes would mean wasting resources (mainly computation time).</p>
<p>Calling this function forces all I/O operations operating queued at the time of the function call operating on the file descriptor <i>iocb-&gt;io_fildes</i> into the synchronized I/O completion state. The <b>io_fsync</b>() function returns immediately but the notification through the method described in <i>io_callback</i> will happen only after all requests for this file descriptor have terminated and the file is synchronized. This also means that requests for this very same file descriptor which are queued after the synchronization request are not affected.</p> <h2>RETURN VALUES</h2>
<p>Returns <b>0</b>, otherwise returns <i>errno</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>iocbs</i> referenced data outside of the program's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>ctx</i> refers to an uninitialized aio context, the iocb pointed to by <i>iocbs</i> contains an improperly initialized iocb,</dd> 
<dt><b>EBADF</b></dt> 
<dd>The iocb contains a file descriptor that does not exist.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The file specified in the iocb does not support the given io operation.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_getevents</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
