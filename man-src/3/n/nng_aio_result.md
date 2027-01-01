---
title: "nng_aio_result(3)"
name: "nng_aio_result"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_result/"
description: "nng_aio_result – return result of asynchronous operation"
---

<p>nng_aio_result – return result of asynchronous operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_aio_result(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_result() returns the result of the operation associated with the handle <i>aio</i>. If the operation was successful, then 0 is returned. Otherwise a non-zero error code is returned.</p>

<p><br/>
<b>Note</b></p><p>The return value from this function is undefined if the operation <br/> has not completed yet. Either call this from the handle’s completion callback, or after waiting for the operation to complete with nng_aio_wait().</p>
 <h2>RETURN VALUES</h2>
<p>The result of the operation, either zero on success, or an error number on failure.</p> <h2>ERRORS</h2>
<p>NNG_ETIMEDOUT</p>
<p>The operation timed out.</p>
<p>NNG_ECANCELED</p>
<p>The operation was canceled.</p>
<p>Various other return values are possible depending on the operation.</p> <h2>SEE ALSO</h2>
<p>nng_aio_abort(3), nng_aio_alloc(3), nng_aio_wait(3), nng_strerror(3), nng_aio(5), nng(7)</p>
