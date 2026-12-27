---
title: "SSL_get1_builtin_sigalgs(3)"
name: "ssl_get1_builtin_sigalgs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get1_builtin_sigalgs/"
description: "SSL_get1_builtin_sigalgs – get list of built-in signature algorithms"
---

<p>SSL_get1_builtin_sigalgs – get list of built-in signature algorithms</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/tls1.h&gt;
 char *SSL_get1_builtin_sigalgs(OSSL_LIB_CTX *libctx);</code></pre><h2>DESCRIPTION</h2>
<p>Return the colon-separated list of built-in and available TLS signature algorithms. The string returned must be freed by the user using <b>OPENSSL_free</b>(3).</p> <h2>NOTES</h2>
<p>The string may be empty (strlen==0) if none of the built-in TLS signature algorithms can be activated, e.g., if suitable providers are missing.</p> <h2>RETURN VALUES</h2>
<p>NULL may be returned if no memory could be allocated. Otherwise, a newly allocated string is always returned but it may have strlen == 0.</p> <h2>HISTORY</h2>
<p>This function was added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
