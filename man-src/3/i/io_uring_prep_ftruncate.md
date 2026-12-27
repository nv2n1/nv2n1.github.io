---
title: "io_uring_prep_ftruncate(3)"
name: "io_uring_prep_ftruncate"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_ftruncate/"
description: "io_uring_prep_ftruncate – prepare an ftruncate request"
---

<p>io_uring_prep_ftruncate – prepare an ftruncate request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_ftruncate(struct io_uring_sqe *sqe,
                             int fd,
                             loff_t len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_ftruncate</b>(3) function prepares an ftruncate request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> that should get truncated to the length indicated by the <i>len</i> argument.</p>
<p>Applications must define <b>_GNU_SOURCE</b> to obtain the definition of this helper, as <i>loff_t</i> will not be defined without it.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2),</p>
