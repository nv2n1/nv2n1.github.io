---
title: "io_queue_release(3)"
name: "io_queue_release"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_queue_release/"
description: "io_queue_release – Release the context associated with the userspace handle"
---

<p>io_queue_release – Release the context associated with the userspace handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
int io_queue_release(io_context_t ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_queue_release</b> destroys the context associated with the userspace handle. May cancel any outstanding AIOs and block on completion.</p> <h2>RETURN VALUES</h2>
<p>On success, <b>io_queue_release</b>() returns <b>0</b>. Otherwise, -error is return, where error is one of the Exxx values defined in the Errors section.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>ctx</i> refers to an uninitialized aio context, the <i>iocb</i> pointed to by <i>iocbs</i> contains an improperly initialized <i>iocb</i>.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>Not implemented.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_init</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait(3),</b> <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
