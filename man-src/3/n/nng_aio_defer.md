---
title: "nng_aio_defer(3)"
name: "nng_aio_defer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_defer/"
description: "nng_aio_defer – defer asynchronous I/O operation"
---

<p>nng_aio_defer – defer asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef void (*nng_aio_cancelfn)(nng_aio *aio, void *arg, int err);
void nng_aio_defer(nng_aio *aio, nng_aio_cancelfn fn, void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_defer() function marks operation associated with <i>aio</i> as being deferred for asynchronous completion, and also registers a cancellation function <i>fn</i> and associated argument <i>arg</i>, thereby permitting the operation to be canceled.</p>
<p>If the <i>aio</i> is being canceled, the cancellation routine <i>fn</i> will be called with the <i>aio</i>, the <i>arg</i> specified by nng_aio_defer(), and an error value in <i>err</i>, which is the reason that the operation is being canceled.</p>
<p>The operation may not be cancelable; for example it may have already been completed, or be in a state where it is no longer possible to unschedule it. In this case, the <i>cancelfn</i> should just return without making any changes.</p>
<p>If the cancellation routine successfully canceled the operation, it should ensure that nng_aio_finish() is called, with the error code specified by <i>err</i>.</p>

<p><br/>
<b>Important</b></p><p>It is mandatory that I/O providers call <br/> nng_aio_finish() <b>EXACTLY ONCE</b> when they are finished with the operation.</p>
 
<p><br/>
<b>Note</b></p><p>This function is only for I/O providers (those actually performing <br/> the operation such as HTTP handler functions or transport providers); ordinary users of the <i>aio</i> should not call this function.</p>
 
<p><br/>
<b>Note</b></p><p>Care must be taken to ensure that cancellation and completion of <br/> the routine are multi-thread safe; this will usually involve the use of locks or other synchronization primitives.</p>
 
<p><br/>
<b>Tip</b></p><p>For operations that complete synchronously, without any need to be <br/> deferred, the provider should not bother to call nng_aio_defer(), although it is harmless if it does.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_cancel(3), nng_aio_finish(3), nng_aio_result(3), nng_aio(5), nng(7)</p>
