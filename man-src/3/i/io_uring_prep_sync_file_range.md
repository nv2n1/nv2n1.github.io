---
title: "io_uring_prep_sync_file_range(3)"
name: "io_uring_prep_sync_file_range"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_sync_file_range/"
description: "io_uring_prep_sync_file_range – prepare a sync_file_range request"
---

<p>io_uring_prep_sync_file_range – prepare a sync_file_range request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_sync_file_range(struct io_uring_sqe *sqe,
                                   int fd,
                                   unsigned len,
                                   __u64 offset,
                                   int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_sync_file_range</b>(3) function prepares a sync_file_range request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> that should get <i>len</i> bytes synced started at offset <i>offset</i> and with modifier flags in the <i>flags</i> argument.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a></b>(2) request. See that man page for details on the arguments.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a></b>(2)</p>
