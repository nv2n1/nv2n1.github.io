---
title: "io_uring_get_probe_ring(3)"
name: "io_uring_get_probe_ring"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_get_probe_ring/"
description: "io_uring_get_probe_ring – get probe information from an existing ring"
---

<p>io_uring_get_probe_ring – get probe information from an existing ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
struct io_uring_probe *io_uring_get_probe_ring(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_get_probe_ring</b>(3) function returns probe information for the io_uring instance specified by <i>ring</i>. This allows the application to determine which opcodes are supported by the kernel.</p>
<p>The returned probe structure and must be freed by the application using <b>io_uring_free_probe</b>(3) when no longer needed.</p>
<p>This function is similar to <b>io_uring_get_probe</b>(3), except it uses an existing ring instead of creating a temporary one.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a pointer to an allocated <i>struct io_uring_probe</i> on success, or NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_probe</b>(3), <b>io_uring_free_probe</b>(3), <b>io_uring_opcode_supported</b>(3), <b>io_uring_register_probe</b>(3)</p>
