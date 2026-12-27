---
title: "DSAparams_print_fp(3)"
name: "dsaparams_print_fp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsaparams_print_fp/"
description: "RSA_print, RSA_print_fp, DSAparams_print, DSAparams_print_fp, DSA_print, DSA_print_fp, DHparams_print, DHparams_print_fp – print cryptographic parameters"
---

<p>RSA_print, RSA_print_fp, DSAparams_print, DSAparams_print_fp, DSA_print, DSA_print_fp, DHparams_print, DHparams_print_fp – print cryptographic parameters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_print(BIO *bp, const RSA *x, int offset);
 int RSA_print_fp(FILE *fp, const RSA *x, int offset);
 #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DSAparams_print(BIO *bp, const DSA *x);
 int DSAparams_print_fp(FILE *fp, const DSA *x);
 int DSA_print(BIO *bp, const DSA *x, int offset);
 int DSA_print_fp(FILE *fp, const DSA *x, int offset);
 #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DHparams_print(BIO *bp, DH *x);
 int DHparams_print_fp(FILE *fp, const DH *x);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_print_params</b>(3) and <b>EVP_PKEY_print_private</b>(3).</p>
<p>A human-readable hexadecimal output of the components of the RSA key, DSA parameters or key or DH parameters is printed to <b>bp</b> or <b>fp</b>.</p>
<p>The output lines are indented by <b>offset</b> spaces.</p> <h2>RETURN VALUES</h2>
<p><b>DSAparams_print()</b>, <b>DSAparams_print_fp()</b>, <b>DSA_print()</b>, and <b>DSA_print_fp()</b> return 1 for success and 0 or a negative value for failure.</p>
<p><b>DHparams_print()</b> and <b>DHparams_print_fp()</b> return 1 on success, 0 on error.</p> <h2>SEE ALSO</h2>
<pre> L&lt;EVP_PKEY_print_params(3)&gt;,
 L&lt;EVP_PKEY_print_private(3)&gt;,
 L&lt;BN_bn2bin(3)&gt;
</pre> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
