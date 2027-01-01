---
title: "nng_aio_begin(3)"
name: "nng_aio_begin"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_begin/"
description: "nng_aio_begin – begin asynchronous I/O operation"
---

<p>nng_aio_begin – begin asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
bool nng_aio_begin(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_begin() function is called by the I/O provider to indicate that it is going to process the operation.</p>
<p>The function may return false, indicating that the <i>aio</i> has been closed by the caller asynchronously. In this case the provider should abandon the operation and do nothing else.</p>
<p>This operation should be called at the start of any I/O operation, and must be called not more than once for a given I/O operation on a given <i>aio</i>.</p>
<p>Once this function is called, if true is returned, then the provider MUST guarantee that nng_aio_finish() is called for the <i>aio</i> exactly once, when the operation is complete or canceled.</p>

<p><br/>
<b>Note</b></p><p>This function is only for I/O providers (those actually performing <br/> the operation such as HTTP handler functions or transport providers); ordinary users of the <i>aio</i> should not call this function.</p>
 <h2>RETURN VALUES</h2>
<p>true</p>
<p>The operation has been started.</p>
<p>false</p>
<p>The operation cannot be started.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_cancel(3), nng_aio_defer(3), nng_aio_finish(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
