---
title: "io_uring_get_probe(3)"
name: "io_uring_get_probe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_get_probe/"
description: "io_uring_get_probe – get probe instance"
---

<p>io_uring_get_probe – get probe instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
io_uring_probe *io_uring_get_probe(void);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>io_uring_get_probe</b>(3) returns an allocated io_uring_probe structure to the caller. The caller is responsible for freeing the structure with the function <b>io_uring_free_probe</b>(3).</p>
 <h2>NOTES</h2>
<p>Earlier versions of the Linux kernel do not support probe. If the kernel doesn't support probe, this function will return NULL.</p>
 <h2>RETURN VALUE</h2>
<p>On success it returns an allocated io_uring_probe structure, otherwise it returns NULL.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_free_probe</b>(3)</p>
