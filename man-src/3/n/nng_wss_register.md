---
title: "nng_wss_register(3)"
name: "nng_wss_register"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_wss_register/"
description: "nng_wss_register – register WebSocket secure transport"
---

<p>nng_wss_register – register WebSocket secure transport</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/transport/websocket/ws.h&gt;
int nng_wss_register(void);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_wss_register() function registers the <i>wss</i> transport for use.</p>

<p><br/>
<b>Note</b></p><p>This function is deprecated, and may be removed from a future release. <br/> It is no longer necessary to explicitly register transports.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The transport is not supported.</p> <h2>SEE ALSO</h2>
<p>nng_ws(7), nng(7)</p>
