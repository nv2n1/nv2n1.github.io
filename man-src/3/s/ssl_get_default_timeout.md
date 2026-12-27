---
title: "SSL_get_default_timeout(3)"
name: "ssl_get_default_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_default_timeout/"
description: "SSL_get_default_timeout – get default session timeout value"
---

<p>SSL_get_default_timeout – get default session timeout value</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_get_default_timeout(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_default_timeout()</b> returns the default timeout value assigned to SSL_SESSION objects negotiated for the protocol valid for <b>ssl</b>.</p> <h2>NOTES</h2>
<p>Whenever a new session is negotiated, it is assigned a timeout value, after which it will not be accepted for session reuse. If the timeout value was not explicitly set using <b>SSL_CTX_set_timeout</b>(3), the hardcoded default timeout for the protocol will be used.</p>
<p><b>SSL_get_default_timeout()</b> return this hardcoded value, which is 300 seconds for all currently supported protocols.</p> <h2>RETURN VALUES</h2>
<p>See description.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_session_cache_mode</b>(3), <b>SSL_SESSION_get_time</b>(3), <b>SSL_CTX_flush_sessions</b>(3), <b>SSL_get_default_timeout</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
