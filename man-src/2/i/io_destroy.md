---

title: "io_destroy(2)"
name: "io_destroy"
section: "2"
letter: "i"
url: "/docs/linux/man/2-io_destroy/"
description: "io_destroy – destroy an asynchronous I/O context"
---

<p>io_destroy – destroy an asynchronous I/O context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/aio_abi.h&gt;    /* Definition of aio_context_t */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_io_destroy, aio_context_t ctx_id);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: you probably want to use the <b>io_destroy</b>(3) wrapper function provided by <i>libaio</i>; see VERSIONS.</p>
<p>The <b>io_destroy</b>() system call will attempt to cancel all outstanding asynchronous I/O operations against <i>ctx_id</i>, will block on the completion of all operations that could not be canceled, and will destroy the <i>ctx_id</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>io_destroy</b>() returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>ctx_id</i> was not a valid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The AIO context specified by <i>ctx_id</i> is invalid.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>io_destroy</b>() is not implemented on this architecture.</dd>
</dl> <h2>VERSIONS</h2>
<p><a href="https://pagure.io/libaio"><i>libaio</i></a> provides a wrapper function with the same name, but different prototype and return value. You probably want to use that wrapper.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_cancel/">io_cancel</a></b>(2), <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2), <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2), <b>io_destroy</b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
