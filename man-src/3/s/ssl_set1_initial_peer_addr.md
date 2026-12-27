---
title: "SSL_set1_initial_peer_addr(3)"
name: "ssl_set1_initial_peer_addr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set1_initial_peer_addr/"
description: "SSL_set1_initial_peer_addr – set the initial peer address for a QUIC connection"
---

<p>SSL_set1_initial_peer_addr – set the initial peer address for a QUIC connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_set1_initial_peer_addr(SSL *s, const BIO_ADDR *addr);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set1_initial_peer_addr()</b> sets the initial destination peer address to be used for the purposes of establishing a QUIC connection in client mode. This function can be used only on a QUIC connection SSL object, and can be used only before a connection attempt is first made. <i>addr</i> must point to a <b>BIO_ADDR</b> representing a UDP destination address of the server to connect to.</p>
<p>Where a QUIC connection object is provided with a write BIO which supports the <b>BIO_CTRL_DGRAM_GET_PEER</b> control (for example, <b>BIO_s_dgram</b>), the initial destination peer address can be detected automatically; if <b>BIO_CTRL_DGRAM_GET_PEER</b> returns a valid (non-<b>AF_UNSPEC</b>) peer address and no valid peer address has yet been set, this will be set automatically as the initial peer address. This behaviour can be overridden by calling <b>SSL_set1_initial_peer_addr()</b> with a valid peer address explicitly.</p>
<p>The destination address used by QUIC may change over time in response to connection events, such as connection migration (where supported). <b>SSL_set1_initial_peer_addr()</b> configures the destination address used for initial connection establishment, and does not confer any guarantee about the destination address being used for communication at any later time in the connection lifecycle.</p>
<p>This function makes a copy of the address passed by the caller; the <b>BIO_ADDR</b> structure pointed to by <i>addr</i> may be freed by the caller after this function returns.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 on success and 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>BIO_ADDR</b>(3), <b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_set1_initial_peer_addr()</b> function was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
