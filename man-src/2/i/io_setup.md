---

title: "io_setup(2)"
name: "io_setup"
section: "2"
letter: "i"
url: "/docs/linux/man/2-io_setup/"
description: "io_setup – create an asynchronous I/O context"
---

<p>io_setup – create an asynchronous I/O context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/aio_abi.h&gt;
#include &lt;sys/syscall.h&gt;    /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_io_setup, unsigned int n, aio_context_t *ctx_idp);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: you probably want to use the <b>io_setup</b>(3) wrapper function provided by <i>libaio</i>; see VERSIONS.</p>
<p>The <b>io_setup</b>() system call creates an asynchronous I/O context suitable for concurrently processing <i>n</i> operations. The <i>ctx_idp</i> argument must not point to an AIO context that already exists, and must be initialized to 0 prior to the call. On successful creation of the AIO context, <i>*ctx_idp</i> is filled in with the resulting handle.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>io_setup</b>() returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The specified <i>n</i> exceeds the limit of available events, as defined in <i>/proc/sys/fs/aio-max-nr</i> (see <b>proc_sys_fs</b>(5)).</dd> 
<dt><b>EFAULT</b></dt> 
<dd>An invalid pointer is passed for <i>ctx_idp</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>*ctx_idp</i> is not initialized to 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The specified <i>n</i> exceeds internal limits. <i>n</i> should be greater than 0.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel resources are available.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>io_setup</b>() is not implemented on this architecture.</dd>
</dl> <h2>VERSIONS</h2>
<p><a href="https://pagure.io/libaio"><i>libaio</i></a> provides a wrapper function with the same name, but different prototype and return value. You probably want to use that wrapper.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_cancel/">io_cancel</a></b>(2), <b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2), <b><a href="/docs/linux/man/2-io_getevents/">io_getevents</a></b>(2), <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2), <b>io_setup</b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
