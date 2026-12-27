---
title: "io_uring_opcode_supported(3)"
name: "io_uring_opcode_supported"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_opcode_supported/"
description: "io_uring_opcode_supported – is op code supported?"
---

<p>io_uring_opcode_supported – is op code supported?</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_opcode_supported(struct io_uring_probe *probe,
                              int opcode);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>io_uring_opcode_supported</b>(3) allows the caller to determine if the passed in <i>opcode</i> belonging to the <i>probe</i> param is supported. An instance of the io_uring_probe instance can be obtained by calling the function <b>io_uring_get_probe</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>On success it returns 1, otherwise it returns 0.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_probe</b>(3)</p>
