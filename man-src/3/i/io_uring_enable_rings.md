---
title: "io_uring_enable_rings(3)"
name: "io_uring_enable_rings"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_enable_rings/"
description: "io_uring_enable_rings – enable a disabled ring"
---

<p>io_uring_enable_rings – enable a disabled ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_enable_rings(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_enable_rings</b>(3) function enables a ring after having created it with the <b>IORING_SETUP_R_DISABLED</b> flag to <b>io_uring_queue_init</b>(3)</p>
<p>It is not possible to submit work to such a ring until this function has been successfully called.</p>
 <h2>RETURN VALUE</h2>
<p><b>io_uring_enable_rings</b>(3) returns 0 on success. It otherwise returns a negative error code. It does not write to <b>errno</b>.</p>
 <h2>ERRORS</h2>
<dl> 
<dt><b>EBADFD</b></dt> 
<dd>The ring was not disabled.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)</p>
