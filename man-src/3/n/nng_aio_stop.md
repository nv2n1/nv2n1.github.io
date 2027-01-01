---
title: "nng_aio_stop(3)"
name: "nng_aio_stop"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_stop/"
description: "nng_aio_stop – stop asynchronous I/O operation"
---

<p>nng_aio_stop – stop asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_stop(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_stop() function stops the asynchronous I/O operation associated with <i>aio</i> by aborting with NNG_ECANCELED, and then waits for it to complete or to be completely aborted, and for the callback associated with the <i>aio</i> to have completed executing.</p>
<p>Further calls to nng_aio_begin() using this <i>aio</i> will return false.</p>
<p>It is safe to call this for an <i>aio</i>, even when no operation is currently pending for it.</p>

<p><br/>
<b>Tip</b></p><p>When multiple asynchronous I/O handles are in use and need to be <br/> shut down, it is safest to stop all of them, before deallocating any of them with nng_aio_free(), particularly if the callbacks might attempt to reschedule additional operations.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_cancel(3), nng_aio_free(3), nng_aio_begin(3), nng_aio_wait(3), nng_aio(5), nng(7)</p>
