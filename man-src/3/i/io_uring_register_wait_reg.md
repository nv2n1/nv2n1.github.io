---
title: "io_uring_register_wait_reg(3)"
name: "io_uring_register_wait_reg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_wait_reg/"
description: "io_uring_register_wait_reg – register wait regions with io_uring"
---

<p>io_uring_register_wait_reg – register wait regions with io_uring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_wait_reg(struct io_uring *ring,
                               struct io_uring_reg_wait *reg,
                               int nr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_wait_reg</b>(3) function registers wait regions with the io_uring instance specified by <i>ring</i>. The <i>reg</i> argument is a pointer to an array of <i>struct io_uring_reg_wait</i> of <i>nr</i> entries.</p>
<p>Wait regions allow registering timeout and signal mask information that can be reused across multiple wait operations without copying the data for each call. This is used in conjunction with <b>io_uring_submit_and_wait_reg</b>(3) to reduce the overhead of wait operations.</p>
<p>See <b>io_uring_register_region</b>(3) for registering the underlying memory region.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit_and_wait_reg</b>(3), <b>io_uring_register_region</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2)</p>
