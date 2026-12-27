---
title: "io_cancel(3)"
name: "io_cancel"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_cancel/"
description: "io_cancel – Cancel io requests"
---

<p>io_cancel – Cancel io requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
int io_cancel(io_context_t ctx, struct iocb *iocb);
struct iocb {
	void		*data; /* Return in the io completion event */
	unsigned	key;	/* For use in identifying io requests */
	short		aio_lio_opcode;
	short		aio_reqprio; 	/* Not used */
	int		aio_fildes;
};</code></pre><h2>DESCRIPTION</h2>
<p>Attempts to cancel an <i>iocb</i> previously passed to <b>io_submit</b>(3). If the operation is successfully cancelled, the resulting event is copied into the memory pointed to by result without being placed into the completion queue.</p>
<p>When one or more requests are asynchronously processed, it might be useful in some situations to cancel a selected operation, e.g., if it becomes obvious that the written data is no longer accurate and would have to be overwritten soon. As an example, assume an application, which writes data in files in a situation where new incoming data would have to be written in a file which will be updated by an enqueued request.</p> <h2>RETURN VALUES</h2>
<p><i>0</i> is returned on success, otherwise returns <i>errno</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>If any of the data structures pointed to are invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>If <i>aio_context</i> specified by <i>ctx</i> is invalid.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>If the <i>iocb</i> specified was not cancelled.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>If not implemented.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
