---
title: "io_queue_run(3)"
name: "io_queue_run"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_queue_run/"
description: "io_queue_run – Handle completed io requests"
---

<p>io_queue_run – Handle completed io requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
int io_queue_run(io_context_t ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_queue_run</b>() attempts to read all the events from the completion queue for the aio_context specified by <i>ctx</i>.</p> <h2>RETURN VALUES</h2>
<p>May return <b>0</b> if no events are available. Will fail with -<b>ENOSYS</b> if not implemented.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>iocbs</i> referenced data outside of the program's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>ctx</i> refers to an uninitialized aio context, the <i>iocb</i> pointed to by <i>iocbs</i> contains an improperly initialized iocb.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>Not implemented.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_release</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
