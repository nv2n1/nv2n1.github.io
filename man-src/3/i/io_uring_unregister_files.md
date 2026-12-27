---
title: "io_uring_unregister_files(3)"
name: "io_uring_unregister_files"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_unregister_files/"
description: "io_uring_unregister_files – unregister file descriptors"
---

<p>io_uring_unregister_files – unregister file descriptors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_unregister_files(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_unregister_files</b>(3) function unregisters the file descriptors previously registered to the <i>ring</i>.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_unregister_files</b>(3) returns 0. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_files</b>(3)</p>
