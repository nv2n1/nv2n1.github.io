---
title: "io_setup(3)"
name: "io_setup"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_setup/"
description: "io_setup – create an asynchronous I/O context"
---

<p>io_setup – create an asynchronous I/O context</p> <h2>LIBRARY</h2>
<p>Asynchronous I/O library (<i>libaio</i>, <i>-laio</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaio.h&gt;
long io_setup(unsigned int n, io_context_t *ctx_idp);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_setup</b>() creates an asynchronous I/O context suitable for concurrently processing <i>n</i> operations.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>io_setup</b>() returns 0. On error, a negative error code is returned to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2).</p> <h2>STANDARDS</h2>
<p>libaio.</p> <h2>HISTORY</h2>
<p>libaio.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_setup/">io_setup</a></b>(2), <b>io</b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
