---
title: "nng_aio_finish(3)"
name: "nng_aio_finish"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_finish/"
description: "nng_aio_finish – finish asynchronous I/O operation"
---

<p>nng_aio_finish – finish asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_finish(nng_aio *aio, int err);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_finish() function marks operation associated with <i>aio</i> as complete, with the status <i>err</i>. This will be the result returned by nng_aio_result().</p>
<p>This function causes the callback associated with the <i>aio</i> to called.</p>

<p><br/>
<b>Important</b></p><p>It is mandatory that operation providers call this function <br/> <b>exactly once</b> when they are finished with the operation. After calling this function they <b>must not</b> perform any further accesses to the <i>aio</i>.</p>
 
<p><br/>
<b>Note</b></p><p>This function is only for I/O providers (those actually performing <br/> the operation such as HTTP handler functions or transport providers); ordinary users of the <i>aio</i> should not have any need for this function.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_begin(3), nng_aio_cancel(3), nng_aio_defer(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
