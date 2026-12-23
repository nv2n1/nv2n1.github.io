---
title: "io_destroy(3)"
name: "io_destroy"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_destroy/"
description: "io_destroy – destroy an asynchronous I/O context"
---

<p>io_destroy – destroy an asynchronous I/O context</p> <h2>LIBRARY</h2>
<p>Asynchronous I/O library (<i>libaio</i>, <i>-laio</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaio.h&gt;
long io_destroy(io_context_t *ctx_idp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_destroy</b>() system call will attempt to cancel all outstanding asynchronous I/O operations against <i>ctx_id</i>, will block on the completion of all operations that could not be canceled, and will destroy the <i>ctx_id</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>io_destroy</b>() returns 0. On error, a negative error code is returned to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2).</p> <h2>STANDARDS</h2>
<p>libaio.</p> <h2>HISTORY</h2>
<p>libaio.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_destroy/">io_destroy</a></b>(2), <b>io</b>(3), <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
