---
title: "nng_socket_id(3)"
name: "nng_socket_id"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_socket_id/"
description: "nng_socket_id – return numeric socket identifier"
---

<p>nng_socket_id – return numeric socket identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_socket_id(nng_socket s);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_socket_id() function returns a positive identifier for the socket <i>s</i>, if it is valid. Otherwise it returns -1.</p>

<p><br/>
<b>Note</b></p><p>A socket is considered valid if it was ever opened with a protocol <br/> constructor, such as the nng_req0_open() function. Sockets that are allocated on the stack or statically should be initialized with the macro NNG_SOCKET_INITIALIZER to ensure that they cannot be confused with a valid socket before they are opened.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns the positive value for the socket identifier, or -1 if the socket is invalid.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_socket(5), nng(7)</p>
