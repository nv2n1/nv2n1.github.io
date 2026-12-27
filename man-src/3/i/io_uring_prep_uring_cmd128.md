---
title: "io_uring_prep_uring_cmd128(3)"
name: "io_uring_prep_uring_cmd128"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_uring_cmd128/"
description: "io_uring_prep_uring_cmd128 – prepare a uring_cmd request"
---

<p>io_uring_prep_uring_cmd128 – prepare a uring_cmd request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_uring_cmd128(struct io_uring_sqe *sqe,
                                           int cmd_op,
                                           int fd);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_uring_cmd128</b>(3) function prepares uring_cmd (fd specific) request for a 128 byte submission queue entry. The submission queue entry <i>sqe</i> is setup to use the filedescriptor <i>fd</i> to send file descriptor specific <i>cmd_op</i>.</p>
<p>The reserved fields are initialized to 0. Otherwise the caller has to set up any submission queue entry's operation specific fields.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_prep_uring_cmd</b>(3), <b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3),</p>
