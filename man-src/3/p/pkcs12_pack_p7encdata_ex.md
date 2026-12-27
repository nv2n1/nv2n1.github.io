---
title: "PKCS12_pack_p7encdata_ex(3)"
name: "pkcs12_pack_p7encdata_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_pack_p7encdata_ex/"
description: "PKCS12_pack_p7encdata, PKCS12_pack_p7encdata_ex – Pack a set of PKCS#12 safeBags into a PKCS#7 encrypted data object"
---

<p>PKCS12_pack_p7encdata, PKCS12_pack_p7encdata_ex – Pack a set of PKCS#12 safeBags into a PKCS#7 encrypted data object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 PKCS7 *PKCS12_pack_p7encdata(int pbe_nid, const char *pass, int passlen,
                              unsigned char *salt, int saltlen, int iter,
                              STACK_OF(PKCS12_SAFEBAG) *bags);
 PKCS7 *PKCS12_pack_p7encdata_ex(int pbe_nid, const char *pass, int passlen,
                                 unsigned char *salt, int saltlen, int iter,
                                 STACK_OF(PKCS12_SAFEBAG) *bags,
                                 OSSL_LIB_CTX *ctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_pack_p7encdata()</b> generates a PKCS#7 ContentInfo object of encrypted-data type from the set of safeBags <i>bags</i>. The algorithm ID in <i>pbe_nid</i> can be a PKCS#12 or PKCS#5 password based encryption algorithm, or a cipher algorithm. If a cipher algorithm is passed, the PKCS#5 PBES2 algorithm will be used with this cipher as a parameter. The password <i>pass</i> of length <i>passlen</i>, salt <i>salt</i> of length <i>saltlen</i> and iteration count <i>iter</i> are inputs into the encryption operation.</p>
<p><b>PKCS12_pack_p7encdata_ex()</b> operates similar to the above but allows for a library context <i>ctx</i> and property query <i>propq</i> to be used to select the algorithm implementation.</p> <h2>RETURN VALUES</h2>
<p>A <b>PKCS7</b> object if successful, or NULL if an error occurred.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 2315 (&lt;https://tools.ietf.org/html/rfc2315&gt;)</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_pbe_crypt_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>PKCS12_pack_p7encdata_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
