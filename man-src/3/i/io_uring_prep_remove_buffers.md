---
title: "io_uring_prep_remove_buffers(3)"
name: "io_uring_prep_remove_buffers"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_remove_buffers/"
description: "io_uring_prep_remove_buffers – prepare a remove buffers request"
---

<p>io_uring_prep_remove_buffers – prepare a remove buffers request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_remove_buffers(struct io_uring_sqe *sqe,
                                   int nr,
                                   int bgid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_remove_buffers</b>(3) function prepares a request for removing previously supplied buffers. The submission queue entry <i>sqe</i> is setup to remove <i>nr</i> number of buffers from the buffer group ID indicated by <i>bgid</i>.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <i>res</i> will contain the number of successfully removed buffers. On error, the following errors can occur.</p>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel was unable to allocate memory for the request.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd>No buffers exist at the specified <i>bgid</i> buffer group ID.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b>io_uring_prep_provide_buffers</b>(3)</p>
