---
title: "io_queue_init(3)"
name: "io_queue_init"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_queue_init/"
description: "io_queue_init – Initialize asynchronous io state machine"
---

<p>io_queue_init – Initialize asynchronous io state machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;libaio.h&gt;
int io_queue_init(int maxevents, io_context_t *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_queue_init</b>() attempts to create an aio context capable of receiving at least <i>maxevents</i> events. <i>ctx</i> must point to an aio context that already exists and must be initialized to <b>0</b> before the call. If the operation is successful, <i>*cxtp</i> is filled with the resulting handle.</p> <h2>RETURN VALUES</h2>
<p>On success, <b>io_queue_init</b>() returns <b>0</b>. Otherwise, -error is return, where error is one of the Exxx values defined in the <b>ERRORS</b> section.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>iocbs</i> referenced data outside of the program's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>maxevents</i> is &lt;= <b>0</b> or <i>ctx</i> is an invalid memory location.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>Not implemented.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd><i>maxevents &gt; max_aio_reqs</i> where <i>max_aio_reqs</i> is a tunable value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io</b>(3), <b>io_cancel</b>(3), <b>io_fsync</b>(3), <b>io_getevents</b>(3), <b>io_prep_fsync</b>(3), <b>io_prep_pread</b>(3), <b>io_prep_pwrite</b>(3), <b>io_queue_release</b>(3), <b>io_queue_run</b>(3), <b>io_queue_wait</b>(3), <b>io_set_callback</b>(3), <b>io_submit</b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>
