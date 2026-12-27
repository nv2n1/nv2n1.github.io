---
title: "SSL_SESSION_set_protocol_version(3)"
name: "ssl_session_set_protocol_version"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_set_protocol_version/"
description: "SSL_SESSION_get_protocol_version, SSL_SESSION_set_protocol_version – get and set the session protocol version"
---

<p>SSL_SESSION_get_protocol_version, SSL_SESSION_set_protocol_version – get and set the session protocol version</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_SESSION_get_protocol_version(const SSL_SESSION *s);
 int SSL_SESSION_set_protocol_version(SSL_SESSION *s, int version);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_get_protocol_version()</b> returns the protocol version number used by session <b>s</b>.</p>
<p><b>SSL_SESSION_set_protocol_version()</b> sets the protocol version associated with the SSL_SESSION object <b>s</b> to the value <b>version</b>. This value should be a version constant such as <b>TLS1_3_VERSION</b> etc. For example, this could be used to set up a session based PSK (see <b>SSL_CTX_set_psk_use_session_callback</b>(3)).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_get_protocol_version()</b> returns a number indicating the protocol version used for the session; this number matches the constants <i>e.g.</i> <b>TLS1_VERSION</b>, <b>TLS1_2_VERSION</b> or <b>TLS1_3_VERSION</b>.</p>
<p>Note that the <b>SSL_SESSION_get_protocol_version()</b> function does <b>not</b> perform a null check on the provided session <b>s</b> pointer.</p>
<p><b>SSL_SESSION_set_protocol_version()</b> returns 1 on success or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_psk_use_session_callback</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_get_protocol_version()</b> function was added in OpenSSL 1.1.0. The <b>SSL_SESSION_set_protocol_version()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
