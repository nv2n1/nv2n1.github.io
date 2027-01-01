---
title: "nng_socket_raw(3)"
name: "nng_socket_raw"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_socket_raw/"
description: "nng_socket_raw – return whether socket is cooked or raw"
---

<p>nng_socket_raw – return whether socket is cooked or raw</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_socket_raw(nng_socket s, bool *raw);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_socket_raw() function stores true in <i>raw</i> if the socket is in raw mode, otherwise it stores false.</p>

<p><br/>
<b>Tip</b></p><p>This function should be used in place of the NNG_OPT_RAW option in new code.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns zero on success, or an error if the socket is invalid.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>Parameter <i>s</i> does not refer to an open socket.</p> <h2>SEE ALSO</h2>
<p>nng_socket(5), nng(7)</p>
