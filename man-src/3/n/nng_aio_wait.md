---
title: "nng_aio_wait(3)"
name: "nng_aio_wait"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_wait/"
description: "nng_aio_wait – wait for asynchronous I/O operation"
---

<p>nng_aio_wait – wait for asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_wait(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_wait() function waits for an asynchronous I/O operation to complete. If the operation has not been started, or has already completed, then it returns immediately.</p>
<p>If a callback was set with <i>aio</i> when it was allocated, then this function will not be called until the callback has completed.</p>

<p><br/>
<b>Important</b></p><p>This function should never be called from a function that itself <br/> is a callback of an aio, either this one or any other. Doing so may result in a deadlock.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_abort(3), nng_aio_alloc(3), nng_aio_busy(3), nng_aio(5), nng(7)</p>
