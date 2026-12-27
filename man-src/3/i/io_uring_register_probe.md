---
title: "io_uring_register_probe(3)"
name: "io_uring_register_probe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_probe/"
description: "io_uring_register_probe – register probe with io_uring"
---

<p>io_uring_register_probe – register probe with io_uring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_probe(struct io_uring *ring,
                            struct io_uring_probe *p,
                            unsigned nr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_probe</b>(3) function queries the kernel for supported io_uring opcodes and fills in the probe structure <i>p</i>. The <i>ring</i> argument specifies the io_uring instance to query, and <i>nr</i> specifies the maximum number of opcodes to query.</p>
<p>The probe structure contains information about which opcodes are supported by the kernel. Applications can use <b>io_uring_opcode_supported</b>(3) to check if a specific opcode is supported after calling this function.</p>
<p>Most applications should use <b>io_uring_get_probe</b>(3) or <b>io_uring_get_probe_ring</b>(3) instead, which allocate and fill in the probe structure automatically.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_probe</b>(3), <b>io_uring_get_probe_ring</b>(3), <b>io_uring_opcode_supported</b>(3), <b>io_uring_free_probe</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2)</p>
