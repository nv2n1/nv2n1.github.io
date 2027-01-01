---
title: "nng_aio_cancel(3)"
name: "nng_aio_cancel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_cancel/"
description: "nng_aio_cancel – cancel asynchronous I/O operation"
---

<p>nng_aio_cancel – cancel asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_cancel(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_cancel() function aborts an operation previously started with the handle <i>aio</i>. If the operation is aborted, then the callback for the handle will be called, and the function nng_aio_result() will return the error NNG_ECANCELED.</p>
<p>This function does not wait for the operation to be fully aborted, but returns immediately.</p>
<p>If no operation is currently in progress (either because it has already finished, or no operation has been started yet), then this function has no effect.</p>

<p><br/>
<b>Note</b></p><p>This function is the same as calling <br/> nng_aio_abort() with the error NNG_ECANCELED.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_abort(3), nng_aio_alloc(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
