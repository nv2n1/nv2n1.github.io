---
title: "io_uring_prep_nop128(3)"
name: "io_uring_prep_nop128"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_nop128/"
description: "io_uring_prep_nop128 – prepare a nop request"
---

<p>io_uring_prep_nop128 – prepare a nop request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_nop128(struct io_uring_sqe *sqe);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_nop128</b>(3) function prepares nop (no operation) request for a 128-byte entry. The submission queue entry <i>sqe</i> does not require any additional setup.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_prep_nop</b>(3), <b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3),</p>
