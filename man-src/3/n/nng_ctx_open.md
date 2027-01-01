---
title: "nng_ctx_open(3)"
name: "nng_ctx_open"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_ctx_open/"
description: "nng_ctx_open – create context"
---

<p>nng_ctx_open – create context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_ctx_open(nng_ctx *ctxp, nng_socket s);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_ctx_open() function creates a separate context to be used with the socket <i>s</i>, and returns it at the location pointed by <i>ctxp</i>.</p>

<p><br/>
<b>Note</b></p><p>Not every protocol supports creation of separate contexts.</p>
 <p>Contexts allow the independent and concurrent use of stateful operations using the same socket. For example, two different contexts created on a <i>rep</i> socket can each receive requests, and send replies to them, without any regard to or interference with each other.</p>

<p>TIP: Using contexts is an excellent way to write simpler concurrent applications, while retaining the benefits of the protocol-specific advanced processing, avoiding the need to bypass that with raw mode sockets.</p>

<p><br/>
<b>Note</b></p><p>Use of contexts with raw mode sockets is <br/> nonsensical, and not supported.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol does not support separate contexts, or the socket was opened in raw mode.</p> <h2>SEE ALSO</h2>
<p>nng_ctx_close(3), nng_ctx_getopt(3), nng_ctx_recv(3), nng_ctx_send(3), nng_ctx_setopt(3), nng_strerror(3), nng_ctx(5), nng_socket(5), nng_rep(7), nng_req(7), nng(7)</p>
