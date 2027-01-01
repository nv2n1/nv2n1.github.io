---
title: "nng_socket_proto_name(3)"
name: "nng_socket_proto_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_socket_proto_name/"
description: "nng_socket_proto_name – obtain the socket protocol name"
---

<p>nng_socket_proto_name – obtain the socket protocol name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_socket_proto_name(nng_socket s, const char **name);
int nng_socket_peer_name(nng_socket s, const char **name);</code></pre><h2>DESCRIPTION</h2>
<p>These functions store the protocol name of either the socket <i>s</i>, or its natural peer, in _name.</p>

<p><br/>
<b>Note</b></p><p>The string value obtained by these functions is statically stored <br/> as part of the program text, and must not be freed or modified.</p>
 
<p><br/>
<b>Tip</b></p><p>These functions should be used in place of the NNG_OPT_PROTONAME and NNG_OPT_PEERNAME <br/> options in new code.</p>
 <h2>RETURN VALUES</h2>
<p>These functions return zero on success, or an error if the socket is invalid.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>Parameter <i>s</i> does not refer to an open socket.</p> <h2>SEE ALSO</h2>
<p>nng_socket(5), nng(7)</p>
