---
title: "io_prep_pwrite(3)"
name: "io_prep_pwrite"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_prep_pwrite/"
description: "io_prep_pwrite – Set up iocb for asynchronous writes"
---

<p>io_prep_pwrite – Set up iocb for asynchronous writes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
inline void io_prep_pwrite(struct iocb *iocb, int fd, void *buf, size_t count, long long offset);
struct iocb {
	void		*data;
	unsigned	key;
	short		aio_lio_opcode;
	short		aio_reqprio;
	int		aio_fildes;
};</code></pre><h2>DESCRIPTION</h2>
<p><b>io_prep_write</b>() is a convenience function for setting up parallel writes.</p>
<p>The first <i>iocb-&gt;u.c.nbytes = count</i> bytes of the file for which <i>iocb-&gt;aio_fildes = fd</i> is a descriptor are written from the buffer starting at <i>iocb-&gt;u.c.buf = buf</i>. Writing starts at the absolute position <i>ioc-&gt;u.c.offset = offset</i> in the file.</p>
<p>This function returns immediately. To schedule the operation, the function <b>io_submit</b>(3) must be called.</p>
<p>Simultaneous asynchronous operations using the same iocb produce undefined results.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
