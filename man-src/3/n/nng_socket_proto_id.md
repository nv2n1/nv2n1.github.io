---
title: "nng_socket_proto_id(3)"
name: "nng_socket_proto_id"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_socket_proto_id/"
description: "nng_socket_proto_id – obtain the socket protocol id"
---

<p>nng_socket_proto_id – obtain the socket protocol id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_socket_proto_id(nng_socket s, uint16_t *id);
int nng_socket_peer_id(nng_socket s, uint16_t *id);</code></pre><h2>DESCRIPTION</h2>
<p>These functions store the 16-bit protocol identifier of either the socket <i>s</i>, or its natural peer, in <i>id</i>.</p>

<p><br/>
<b>Tip</b></p><p>These functions should be used in place of the NNG_OPT_PROTO and NNG_OPT_PEER <br/> options in new code.</p>
 <h2>RETURN VALUES</h2>
<p>These functions return zero on success, or an error if the socket is invalid.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>Parameter <i>s</i> does not refer to an open socket.</p> <h2>SEE ALSO</h2>
<p>nng_socket(5), nng(7)</p>
