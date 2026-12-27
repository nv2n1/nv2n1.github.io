---
title: "SSL_get_psk_identity_hint(3)"
name: "ssl_get_psk_identity_hint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_psk_identity_hint/"
description: "SSL_get_psk_identity, SSL_get_psk_identity_hint – get PSK client identity and hint"
---

<p>SSL_get_psk_identity, SSL_get_psk_identity_hint – get PSK client identity and hint</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_get_psk_identity_hint(const SSL *ssl);
 const char *SSL_get_psk_identity(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_psk_identity_hint()</b> is used to retrieve the PSK identity hint used during the connection setup related to SSL object <b>ssl</b>. Similarly, <b>SSL_get_psk_identity()</b> is used to retrieve the PSK identity used during the connection setup.</p> <h2>RETURN VALUES</h2>
<p>If non-<b>NULL</b>, <b>SSL_get_psk_identity_hint()</b> returns the PSK identity hint and <b>SSL_get_psk_identity()</b> returns the PSK identity. Both are <b>NULL</b>-terminated. <b>SSL_get_psk_identity_hint()</b> may return <b>NULL</b> if no PSK identity hint was used during the connection setup.</p>
<p>Note that the return value is valid only during the lifetime of the SSL object <b>ssl</b>.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
