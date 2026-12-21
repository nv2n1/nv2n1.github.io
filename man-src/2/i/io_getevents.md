---

title: "io_getevents(2)"
name: "io_getevents"
section: "2"
letter: "i"
url: "/docs/linux/man/2-io_getevents/"
description: "io_getevents – read asynchronous I/O events from the completion queue"
---

<p>io_getevents – read asynchronous I/O events from the completion queue</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/aio_abi.h&gt;    /* Definition of *io_* types */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_io_getevents, aio_context_t ctx_id,
            long min_nr, long nr, struct io_event *events,
            struct timespec *timeout);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: you probably want to use the <b>io_getevents</b>(3) wrapper function provided by <i>libaio</i>; see VERSIONS.</p>
<p>The <b>io_getevents</b>() system call attempts to read at least <i>min_nr</i> events and up to <i>nr</i> events from the completion queue of the AIO context specified by <i>ctx_id</i>.</p>
<p>The <i>timeout</i> argument specifies the amount of time to wait for events, and is specified as a relative timeout in a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure.</p>
<p>The specified time will be rounded up to the system clock granularity and is guaranteed not to expire early.</p>
<p>Specifying <i>timeout</i> as NULL means block indefinitely until at least <i>min_nr</i> events have been obtained.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>io_getevents</b>() returns the number of events read. This may be 0, or a value less than <i>min_nr</i>, if the <i>timeout</i> expired. It may also be a nonzero value less than <i>min_nr</i>, if the call was interrupted by a signal handler.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Either <i>events</i> or <i>timeout</i> is an invalid pointer.</dd> 
<dt><b>EINTR</b></dt> 
<dd>Interrupted by a signal handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>ctx_id</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>min_nr</i> is out of range or <i>nr</i> is out of range.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>io_getevents</b>() is not implemented on this architecture.</dd>
</dl> <h2>VERSIONS</h2>
<p><a href="https://pagure.io/libaio"><i>libaio</i></a> provides a wrapper function with the same name, but different prototype and return value. You probably want to use that wrapper.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_cancel/">io_cancel</a></b>(2), <b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2), <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b><a href="/docs/linux/man/2-io_submit/">io_submit</a></b>(2), <b>io_getevents</b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
