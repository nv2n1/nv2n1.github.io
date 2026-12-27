---
title: "SSL_inject_net_dgram(3)"
name: "ssl_inject_net_dgram"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_inject_net_dgram/"
description: "SSL_inject_net_dgram – inject a datagram as though received from the network"
---

<p>SSL_inject_net_dgram – inject a datagram as though received from the network</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_inject_net_dgram(SSL *s, const unsigned char *buf,
                          size_t buf_len,
                          const BIO_ADDR *peer,
                          const BIO_ADDR *local);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be used to inject a datagram payload to a QUIC connection SSL object. The payload is processed as though it was received from the network. This function can be used for debugging purposes or to allow datagrams to be fed to QUIC from alternative sources.</p>
<p><i>buf</i> is required and must point to a datagram payload to inject. <i>buf_len</i> is the length of the buffer in bytes. The buffer is copied and need not remain valid after this function returns.</p>
<p><i>peer</i> and <i>local</i> are optional values pointing to <b>BIO_ADDR</b> structures describing the remote and local UDP endpoint addresses for the packet. Though the injected packet was not actually received from the network directly by OpenSSL, the packet will be processed as though the received datagram had the given addresses.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 on success or 0 on failure. This function always fails if called on an SSL object which is not a QUIC connection SSL object.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_QUIC_client_method</b>(3), <b>SSL_handle_events</b>(3), <b>SSL_set_blocking_mode</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>SSL_inject_net_dgram()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
