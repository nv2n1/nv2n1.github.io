---

title: "io_cancel(2)"
name: "io_cancel"
section: "2"
letter: "i"
url: "/docs/linux/man/2-io_cancel/"
description: "io_cancel – cancel an outstanding asynchronous I/O operation"
---

<p>io_cancel – cancel an outstanding asynchronous I/O operation</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/aio_abi.h&gt;    /* Definition of needed types */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_io_cancel, aio_context_t ctx_id, struct iocb *iocb,
            struct io_event *result);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: you probably want to use the <b>io_getevents</b>(3) wrapper function provided by <i>libaio</i>; see VERSIONS.</p>
<p>The <b>io_cancel</b>() system call attempts to cancel an asynchronous I/O operation previously submitted with <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2). The <i>iocb</i> argument describes the operation to be canceled and the <i>ctx_id</i> argument is the AIO context to which the operation was submitted. If the operation is successfully canceled, the event will be copied into the memory pointed to by <i>result</i> without being placed into the completion queue.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>io_cancel</b>() returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The <i>iocb</i> specified was not canceled.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>One of the data structures points to invalid data.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The AIO context specified by <i>ctx_id</i> is invalid.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>io_cancel</b>() is not implemented on this architecture.</dd>
</dl> <h2>VERSIONS</h2>
<p><a href="https://pagure.io/libaio"><i>libaio</i></a> provides a wrapper function with the same name, but different prototype and return value. You probably want to use that wrapper.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2), <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2), <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2), <b>io_cancel</b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
