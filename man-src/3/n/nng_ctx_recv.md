---
title: "nng_ctx_recv(3)"
name: "nng_ctx_recv"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_ctx_recv/"
description: "nng_ctx_recv – receive message using context asynchronously"
---

<p>nng_ctx_recv – receive message using context asynchronously</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_ctx_recv(nng_ctx ctx, nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_ctx_recv() receives a message using the context <i>s</i> asynchronously.</p>
<p>When a message is successfully received by the context, it is stored in the <i>aio</i> by an internal call equivalent to nng_aio_set_msg(), then the completion callback on the <i>aio</i> is executed. In this case, nng_aio_result() will return zero. The callback function is responsible for retrieving the message and disposing of it appropriately.</p>

<p><br/>
<b>Important</b></p><p>Failing to accept and dispose of messages in this <br/> case can lead to memory leaks.</p>
 <p>If for some reason the asynchronous receive cannot be completed successfully (including by being canceled or timing out), then the callback will still be executed, but nng_aio_result() will be non-zero.</p>

<p><br/>
<b>Note</b></p><p>The semantics of what receiving a message means varies from protocol to <br/> protocol, so examination of the protocol documentation is encouraged.</p>
 <h2>RETURN VALUES</h2>
<p>None. (The operation completes asynchronously.)</p> <h2>ERRORS</h2>
<p>NNG_ECANCELED</p>
<p>The operation was aborted.</p>
<p>NNG_ECLOSED</p>
<p>The context <i>ctx</i> is not open.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol for context <i>ctx</i> does not support receiving.</p>
<p>NNG_ESTATE</p>
<p>The context <i>ctx</i> cannot receive data in this state.</p>
<p>NNG_ETIMEDOUT</p>
<p>The receive timeout expired.</p> <h2>SEE ALSO</h2>
<p>nng_aio_get_msg(3), nng_aio_set_msg(3), nng_msg_alloc(3), nng_strerror(3), nng_aio(5), nng_ctx(5), nng_msg(5), nng(7)</p>
