---
title: "io_set_callback(3)"
name: "io_set_callback"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_set_callback/"
description: "io_set_callback – Set up io completion callback function"
---

<p>io_set_callback – Set up io completion callback function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
static inline void io_set_callback(struct iocb *iocb, io_callback_t cb);
struct iocb {
	void		*data;
	unsigned	key;
	short		aio_lio_opcode;
	short		aio_reqprio;
	int		aio_fildes;
};
typedef void (*io_callback_t)(io_context_t ctx, struct iocb *iocb, long res, long res2);</code></pre><h2>DESCRIPTION</h2>
<p>The callback is not done if the caller uses raw events from <b>io_getevents</b>(3), only with the library helpers.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
