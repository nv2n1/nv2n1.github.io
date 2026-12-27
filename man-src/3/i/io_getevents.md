---
title: "io_getevents(3)"
name: "io_getevents"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_getevents/"
description: "io_getevents, aio_pgetevents – Read resulting events from io requests"
---

<p>io_getevents, aio_pgetevents – Read resulting events from io requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
struct iocb {
	void		*data;
	unsigned	key;
	short		aio_lio_opcode;
	short		aio_reqprio;
	int		aio_fildes;
};
struct io_event {
        unsigned        PADDED(data, __pad1);
        unsigned        PADDED(obj,  __pad2);
        unsigned        PADDED(res,  __pad3);
        unsigned        PADDED(res2, __pad4);
};
int io_getevents(io_context_t ctx, long nr, struct io_event *events[], struct timespec *timeout);
int io_pgetevents(io_context_t ctx, long nr, struct io_event *events[], struct timespec *timeout, sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>Attempts to read up to <i>nr</i> events from the completion queue for the aio_context specified by <i>ctx</i>.</p> <h2>RETURN VALUES</h2>
<p>May return <b>0</b> if no events are available and the timeout specified by when has elapsed, where <i>when</i> == NULL specifies an infinite timeout. Note that the timeout pointed to by when is relative and will be updated if not NULL and the operation blocks. Will fail with <b>ENOSYS</b> if not implemented.</p> <h3>io_pgetevents()</h3>
<p>The relationship between <b>io_getevents</b>() and <b>io_pgetevents</b>() is analogous to the relationship between <b><a href="/docs/linux/man/2-select/">select</a></b>(2) and <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2): similar to <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b>pgetevents</b>() allows an application to safely wait until either an aio completion event happens or until a signal is caught.</p>
<p>The following <b>io_pgetevents</b>() call:</p>

<pre>ret = io_pgetevents(ctx, min_nr, nr, events, timeout, sigmask);
</pre><p>is equivalent to <i>atomically</i> executing the following calls:</p>

<pre>sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &amp;sigmask, &amp;origmask);
ret = io_getevents(ctx, min_nr, nr, events, timeout);
pthread_sigmask(SIG_SETMASK, &amp;origmask, NULL);
</pre><p>See the description of <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2) for an explanation of why <b>io_pgetevents</b>() is necessary.</p>
<p>If the <i>sigmask</i> argument is specified as NULL, then no signal mask manipulation is performed (and thus <b>io_pgetevents</b>() behaves the same as <b>io_getevents()</b>).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>If <i>ctx</i> is invalid, if <i>min_nr</i> is out of range, if <i>nr</i> is out of range, if <i>when</i> is out of range.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>If any of the memory specified to is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2).</p>
