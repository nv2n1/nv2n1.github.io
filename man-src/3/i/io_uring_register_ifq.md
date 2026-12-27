---
title: "io_uring_register_ifq(3)"
name: "io_uring_register_ifq"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_ifq/"
description: "io_uring_register_ifq – register a zero-copy receive interface queue"
---

<p>io_uring_register_ifq – register a zero-copy receive interface queue</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_ifq(struct io_uring *ring,
                          struct io_uring_zcrx_ifq_reg *reg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_ifq</b>(3) function registers a zero-copy receive interface queue with the io_uring instance specified by <i>ring</i>. Zero-copy receive allows the kernel to place incoming network data directly into application-provided memory without copying.</p>
<p>The <i>reg</i> argument is a pointer to a <i>struct io_uring_zcrx_ifq_reg</i> that describes the interface queue to register. See <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2) for a description of the <b>IORING_REGISTER_ZCRX_IFQ</b> operation and the structure fields.</p>
<p>The io_uring ring must have been created with <b>IORING_SETUP_DEFER_TASKRUN</b> and either <b>IORING_SETUP_CQE32</b> or <b>IORING_SETUP_CQE_MIXED</b> flags set. The caller must have the <b>CAP_NET_ADMIN</b> capability.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)</p>
