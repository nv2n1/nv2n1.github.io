---
title: "SSL_SESSION_get_compress_id(3)"
name: "ssl_session_get_compress_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_get_compress_id/"
description: "SSL_SESSION_get_compress_id – get details about the compression associated with a session"
---

<p>SSL_SESSION_get_compress_id – get details about the compression associated with a session</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 unsigned int SSL_SESSION_get_compress_id(const SSL_SESSION *s);</code></pre><h2>DESCRIPTION</h2>
<p>If compression has been negotiated for an ssl session then <b>SSL_SESSION_get_compress_id()</b> will return the id for the compression method or 0 otherwise. The only built-in supported compression method is zlib which has an id of 1.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_get_compress_id()</b> returns the id of the compression method or 0 if none.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
