---
title: "DSA_generate_key(3)"
name: "dsa_generate_key"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_generate_key/"
description: "DSA_generate_key – generate DSA key pair"
---

<p>DSA_generate_key – generate DSA key pair</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DSA_generate_key(DSA *a);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_keygen_init</b>(3) and <b>EVP_PKEY_keygen</b>(3) as described in <b>EVP_PKEY-DSA</b>(7).</p>
<p><b>DSA_generate_key()</b> expects <b>a</b> to contain DSA parameters. It generates a new key pair and stores it in <b>a-&gt;pub_key</b> and <b>a-&gt;priv_key</b>.</p>
<p>The random generator must be seeded prior to calling <b>DSA_generate_key()</b>. If the automatic seeding or reseeding of the OpenSSL CSPRNG fails due to external circumstances (see <b>RAND</b>(7)), the operation will fail.</p> <h2>RETURN VALUES</h2>
<p><b>DSA_generate_key()</b> returns 1 on success, 0 otherwise. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>DSA_new</b>(3), <b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>DSA_generate_parameters_ex</b>(3)</p> <h2>HISTORY</h2>
<p>This function was deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
