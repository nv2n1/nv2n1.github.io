---
title: "io_uring_register_restrictions(3)"
name: "io_uring_register_restrictions"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_restrictions/"
description: "io_uring_register_restrictions – register restrictions with io_uring"
---

<p>io_uring_register_restrictions – register restrictions with io_uring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_restrictions(struct io_uring *ring,
                                   struct io_uring_restriction *res,
                                   unsigned int nr_res);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_restrictions</b>(3) function registers restrictions with the io_uring instance specified by <i>ring</i>. The <i>res</i> argument is a pointer to an array of <i>struct io_uring_restriction</i> of <i>nr_res</i> entries.</p>
<p>Restrictions allow limiting which opcodes, register operations, or SQE flags are allowed on a ring. This can be used to sandbox io_uring usage.</p>
<p>Restrictions can only be registered if the io_uring ring was started in a disabled state (with <b>IORING_SETUP_R_DISABLED</b> specified in the call to <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)). All restrictions must be registered in a single call before enabling the ring with <b>io_uring_enable_rings</b>(3).</p>
<p>See <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2) for a description of the <b>IORING_REGISTER_RESTRICTIONS</b> operation and the restriction structure.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_enable_rings</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)</p>
