---
title: "nng_aio_abort(3)"
name: "nng_aio_abort"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_abort/"
description: "nng_aio_abort – abort asynchronous I/O operation"
---

<p>nng_aio_abort – abort asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_abort(nng_aio *aio, int err);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_abort() function aborts an operation previously started with the handle <i>aio</i>. If the operation is aborted, then the callback for the handle will be called, and the function nng_aio_result() will return the error <i>err</i>.</p>
<p>This function does not wait for the operation to be fully aborted, but returns immediately.</p>
<p>If no operation is currently in progress (either because it has already finished, or no operation has been started yet), then this function has no effect.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_cancel(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
