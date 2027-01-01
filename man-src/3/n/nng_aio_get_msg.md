---
title: "nng_aio_get_msg(3)"
name: "nng_aio_get_msg"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_get_msg/"
description: "nng_aio_get_msg – get message from asynchronous receive"
---

<p>nng_aio_get_msg – get message from asynchronous receive</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
nng_msg *nng_aio_get_msg(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_get_msg() function gets any message stored in <i>aio</i> as either a result of a successful receive (see nng_recv_aio()) or that was previously stored with nng_aio_set_msg().</p>

<p><br/>
<b>Important</b></p><p>The nng_aio must not have an operation in progress.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_set_msg(3), nng_recv_aio(3), nng_aio(5), nng_msg(5), nng(7)</p>
