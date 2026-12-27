---
title: "DH_compute_key_padded(3)"
name: "dh_compute_key_padded"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dh_compute_key_padded/"
description: "DH_generate_key, DH_compute_key, DH_compute_key_padded – perform Diffie-Hellman key exchange"
---

<p>DH_generate_key, DH_compute_key, DH_compute_key_padded – perform Diffie-Hellman key exchange</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DH_generate_key(DH *dh);
 int DH_compute_key(unsigned char *key, const BIGNUM *pub_key, DH *dh);
 int DH_compute_key_padded(unsigned char *key, const BIGNUM *pub_key, DH *dh);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_derive_init</b>(3) and <b>EVP_PKEY_derive</b>(3).</p>
<p><b>DH_generate_key()</b> performs the first step of a Diffie-Hellman key exchange by generating private and public DH values. By calling <b>DH_compute_key()</b> or <b>DH_compute_key_padded()</b>, these are combined with the other party's public value to compute the shared key.</p>
<p><b>DH_generate_key()</b> expects <b>dh</b> to contain the shared parameters <b>dh-&gt;p</b> and <b>dh-&gt;g</b>. It generates a random private DH value unless <b>dh-&gt;priv_key</b> is already set, and computes the corresponding public value <b>dh-&gt;pub_key</b>, which can then be published.</p>
<p><b>DH_compute_key()</b> computes the shared secret from the private DH value in <b>dh</b> and the other party's public value in <b>pub_key</b> and stores it in <b>key</b>. <b>key</b> must point to <b>DH_size(dh)</b> bytes of memory. The padding style is RFC 5246 (8.1.2) that strips leading zero bytes. It is not constant time due to the leading zero bytes being stripped. The return value should be considered public.</p>
<p><b>DH_compute_key_padded()</b> is similar but stores a fixed number of bytes. The padding style is NIST SP 800-56A (C.1) that retains leading zero bytes. It is constant time due to the leading zero bytes being retained. The return value should be considered public.</p> <h2>RETURN VALUES</h2>
<p><b>DH_generate_key()</b> returns 1 on success, 0 otherwise.</p>
<p><b>DH_compute_key()</b> returns the size of the shared secret on success, -1 on error.</p>
<p><b>DH_compute_key_padded()</b> returns <b>DH_size(dh)</b> on success, -1 on error.</p>
<p>The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_derive</b>(3), <b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b><a href="/docs/linux/man/3-dh_size/">DH_size</a></b>(3)</p> <h2>HISTORY</h2>
<p><b>DH_compute_key_padded()</b> was added in OpenSSL 1.0.2.</p>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
