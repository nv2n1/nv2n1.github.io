---
title: "nng_aio_set_msg(3)"
name: "nng_aio_set_msg"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_set_msg/"
description: "nng_aio_set_msg – set message for asynchronous send"
---

<p>nng_aio_set_msg – set message for asynchronous send</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_aio_set_msg(nng_aio *aio, nng_msg *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_set_msg() function sets the message that will be used for an asynchronous send operation (see nng_send_aio()).</p>

<p><br/>
<b>Important</b></p><p>The nng_aio must not have an operation in progress.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_get_msg(3), nng_send_aio(3), nng_aio(5), nng_msg(5), nng(7)</p>
