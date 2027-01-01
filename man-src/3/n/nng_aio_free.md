---
title: "nng_aio_free(3)"
name: "nng_aio_free"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_free/"
description: "nng_aio_free – free asynchronous I/O handle"
---

<p>nng_aio_free – free asynchronous I/O handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_free(nng_aio *aio);
void nng_aio_reap(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_free() function frees an allocated asynchronous I/O handle. If any operation is in progress, the operation is canceled, and the caller is blocked until the operation is completely canceled, to ensure that it is safe to deallocate the handle and any associated resources. (This is done by implicitly calling nng_aio_stop().)</p>
<p>The nng_aio_reap() function is the same as nng_aio_free(), but does its work in a background thread. This can be useful to discard the <i>aio</i> object from within the callback for the <i>aio</i>.</p>

<p><br/>
<b>Important</b></p><p>Once either of these functions are called, the <i>aio</i> object is invalid and must not be used again.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_stop(3), nng_aio(5), nng(7)</p>
