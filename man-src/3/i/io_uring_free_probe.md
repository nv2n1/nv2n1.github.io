---
title: "io_uring_free_probe(3)"
name: "io_uring_free_probe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_free_probe/"
description: "io_uring_free_probe – free probe instance"
---

<p>io_uring_free_probe – free probe instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_free_probe(struct io_uring_probe *probe);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>io_uring_free_probe</b>(3) frees the <i>probe</i> instance allocated with the <b>io_uring_get_probe</b>(3) function.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_probe</b>(3)</p>
