---
title: "io_prep_fsync(3)"
name: "io_prep_fsync"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_prep_fsync/"
description: "io_prep_fsync – Synchronize a file's complete in-core state with that on disk"
---

<p>io_prep_fsync – Synchronize a file's complete in-core state with that on disk</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
static inline void io_prep_fsync(struct iocb *iocb, int fd);
struct iocb {
	void		*data;
	unsigned	key;
	short		aio_lio_opcode;
	short		aio_reqprio;
	int		aio_fildes;
};</code></pre><h2>DESCRIPTION</h2>
<p>This is an inline convenience function for setting up an <i>iocbv</i> for a <b>FSYNC</b> request.</p>
<p>The file for which</p>
<pre><i>iocb-&gt;aio_fildes = fd</i></pre><p>is a descriptor is set up with the command</p><pre><i>iocb-&gt;aio_lio_opcode = IO_CMD_FSYNC</i></pre>
<p>The <b>io_prep_fsync</b>() function shall set up an <b>IO_CMD_FSYNC</b> operation to asynchronously force all I/O operations associated with the file indicated by the file descriptor <i>aio_fildes</i> member of the <i>iocb</i> structure referenced by the iocb argument and queued at the time of the call to <b>io_submit</b>() to the synchronized I/O completion state. The function call shall return when the synchronization request has been initiated or queued to the file or device (even when the data cannot be synchronized immediately).</p>
<p>All currently queued I/O operations shall be completed as if by a call to <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2); that is, as defined for synchronized I/O file integrity completion. If the operation queued by <b>io_prep_fsync</b>() fails, then, as for <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), outstanding I/O operations are not guaranteed to have been completed.</p>
<p>If <b>io_prep_fsync</b>() succeeds, then it is only the I/O that was queued at the time of the call to <b>io_submit</b>(3) that is guaranteed to be forced to the relevant completion state. The completion of subsequent I/O on the file descriptor is not guaranteed to be completed in a synchronized fashion.</p>
<p>This function returns immediately. To schedule the operation, the function <b>io_submit</b>(3) must be called.</p>
<p>Simultaneous asynchronous operations using the same <i>iocb</i> produce undefined results.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
