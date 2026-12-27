---
title: "io_submit(3)"
name: "io_submit"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_submit/"
description: "io_submit – Submit io requests"
---

<p>io_submit – Submit io requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
int io_submit(io_context_t ctx, long nr, struct iocb *iocbs[]);
struct iocb {
	void		*data;
	unsigned	key;
	short		aio_lio_opcode;
	short		aio_reqprio;
	int		aio_fildes;
};</code></pre><h2>DESCRIPTION</h2>
<p><b>io_submit</b>() submits <i>nr</i> iocbs for processing for a given io context ctx.</p>
<p>The <b>io_submit</b>() function can be used to enqueue an arbitrary number of read and write requests at one time. The requests can all be meant for the same file, all for different files or every solution in between.</p>
<p><b>io_submit</b>() gets the <i>nr</i> requests from the array pointed to by <i>iocbs</i>. The operation to be performed is determined by the <i>aio_lio_opcode</i> member in each element of <i>iocbs</i>. If this field is <b>IO_CMD_PREAD</b> a read operation is enqueued, similar to a call of <i>io_prep_pread</i> for this element of the array (except that the way the termination is signalled is different, as we will see below). If the <i>aio_lio_opcode</i> member is <b>IO_CMD_PWRITE</b> a write operation is enqueued. Otherwise the <i>aio_lio_opcode</i> must be <b>IO_CMD_NOP</b> in which case this element of <i>iocbs</i> is simply ignored. This ``operation'' is useful in situations where one has a fixed array of <b>struct iocb</b> elements from which only a few need to be handled at a time. Another situation is where the <b>io_submit</b>(3) call was canceled before all requests are processed and the remaining requests have to be reissued.</p>
<p>The other members of each element of the array pointed to by <i>iocbs</i> must have values suitable for the operation as described in the documentation for <b>io_prep_pread</b>(3) and <b>io_prep_pwrite</b>(3) above.</p>
<p>The function returns immediately after having enqueued all the requests. On success, <b>io_submit</b>() returns the number of iocbs submitted successfully. Otherwise, -error is return, where error is one of the Exxx values defined in the Errors section.</p>
<p>If an error is detected, then the behavior is undefined.</p>
<p>Simultaneous asynchronous operations using the same iocb produce undefined results.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>iocbs</i> referenced data outside of the program's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>ctx</i> refers to an uninitialized aio context, the iocb pointed to by <i>iocbs</i> contains an improperly initialized iocb,</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>iocb</i> contains a file descriptor that does not exist.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The file specified in the <i>iocb</i> does not support the given io operation.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
