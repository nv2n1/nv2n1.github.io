---
title: "OpenSSL_add_ssl_algorithms(3)"
name: "openssl_add_ssl_algorithms"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_add_ssl_algorithms/"
description: "SSL_library_init, OpenSSL_add_ssl_algorithms – initialize SSL library by registering algorithms"
---

<p>SSL_library_init, OpenSSL_add_ssl_algorithms – initialize SSL library by registering algorithms</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_library_init(void);
 int OpenSSL_add_ssl_algorithms(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_library_init()</b> registers the available SSL/TLS ciphers and digests.</p>
<p><b>OpenSSL_add_ssl_algorithms()</b> is a synonym for <b>SSL_library_init()</b> and is implemented as a macro.</p> <h2>NOTES</h2>
<p><b>SSL_library_init()</b> must be called before any other action takes place. <b>SSL_library_init()</b> is not reentrant.</p> <h2>WARNINGS</h2>
<p><b>SSL_library_init()</b> adds ciphers and digests used directly and indirectly by SSL/TLS.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_library_init()</b> always returns &quot;1&quot;, so it is safe to discard the return value.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b><a href="/docs/linux/man/3-rand_add/">RAND_add</a></b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_library_init()</b> and <b>OpenSSL_add_ssl_algorithms()</b> functions were deprecated in OpenSSL 1.1.0 by <b>OPENSSL_init_ssl()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
