---
title: "BN_get_rfc2409_prime_1024(3)"
name: "bn_get_rfc2409_prime_1024"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_get_rfc2409_prime_1024/"
description: "DH_get_1024_160, DH_get_2048_224, DH_get_2048_256, BN_get0_nist_prime_192, BN_get0_nist_prime_224, BN_get0_nist_prime_256, BN_get0_nist_prime_384, BN_get0_nist_prime_521, BN_get_rfc2409_prime_768, BN_get_rfc2409_prime_1024, BN_get_rfc3526_prime_1536, BN_get_rfc3526_prime_2048, BN_get_rfc3526_prime_3072, BN_get_rfc3526_prime_4096, BN_get_rfc3526_prime_6144, BN_get_rfc3526_prime_8192 – Create standardized public primes or DH pairs"
---

<p>DH_get_1024_160, DH_get_2048_224, DH_get_2048_256, BN_get0_nist_prime_192, BN_get0_nist_prime_224, BN_get0_nist_prime_256, BN_get0_nist_prime_384, BN_get0_nist_prime_521, BN_get_rfc2409_prime_768, BN_get_rfc2409_prime_1024, BN_get_rfc3526_prime_1536, BN_get_rfc3526_prime_2048, BN_get_rfc3526_prime_3072, BN_get_rfc3526_prime_4096, BN_get_rfc3526_prime_6144, BN_get_rfc3526_prime_8192 - Create standardized public primes or DH pairs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;
 const BIGNUM *BN_get0_nist_prime_192(void);
 const BIGNUM *BN_get0_nist_prime_224(void);
 const BIGNUM *BN_get0_nist_prime_256(void);
 const BIGNUM *BN_get0_nist_prime_384(void);
 const BIGNUM *BN_get0_nist_prime_521(void);
 BIGNUM *BN_get_rfc2409_prime_768(BIGNUM *bn);
 BIGNUM *BN_get_rfc2409_prime_1024(BIGNUM *bn);
 BIGNUM *BN_get_rfc3526_prime_1536(BIGNUM *bn);
 BIGNUM *BN_get_rfc3526_prime_2048(BIGNUM *bn);
 BIGNUM *BN_get_rfc3526_prime_3072(BIGNUM *bn);
 BIGNUM *BN_get_rfc3526_prime_4096(BIGNUM *bn);
 BIGNUM *BN_get_rfc3526_prime_6144(BIGNUM *bn);
 BIGNUM *BN_get_rfc3526_prime_8192(BIGNUM *bn);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #include &lt;openssl/dh.h&gt;
 DH *DH_get_1024_160(void);
 DH *DH_get_2048_224(void);
 DH *DH_get_2048_256(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>DH_get_1024_160()</b>, <b>DH_get_2048_224()</b>, and <b>DH_get_2048_256()</b> each return a DH object for the IETF RFC 5114 value. These functions are deprecated. Applications should instead use <b>EVP_PKEY_CTX_set_dh_rfc5114()</b> and <b>EVP_PKEY_CTX_set_dhx_rfc5114()</b> as described in <b>EVP_PKEY_CTX_ctrl</b>(3) or by setting the <b>OSSL_PKEY_PARAM_GROUP_NAME</b> as specified in &quot;DH parameters&quot; in <b>EVP_PKEY-DH</b>(7)) to one of &quot;dh_1024_160&quot;, &quot;dh_2048_224&quot; or &quot;dh_2048_256&quot;.</p>
<p><b>BN_get0_nist_prime_192()</b>, <b>BN_get0_nist_prime_224()</b>, <b>BN_get0_nist_prime_256()</b>, <b>BN_get0_nist_prime_384()</b>, and <b>BN_get0_nist_prime_521()</b> functions return a BIGNUM for the specific NIST prime curve (e.g., P-256).</p>
<p><b>BN_get_rfc2409_prime_768()</b>, <b>BN_get_rfc2409_prime_1024()</b>, <b>BN_get_rfc3526_prime_1536()</b>, <b>BN_get_rfc3526_prime_2048()</b>, <b>BN_get_rfc3526_prime_3072()</b>, <b>BN_get_rfc3526_prime_4096()</b>, <b>BN_get_rfc3526_prime_6144()</b>, and <b>BN_get_rfc3526_prime_8192()</b> functions return a BIGNUM for the specified size from IETF RFC 2409. If <b>bn</b> is not NULL, the BIGNUM will be set into that location as well.</p> <h2>RETURN VALUES</h2>
<p>Defined above.</p> <h2>HISTORY</h2>
<p>The functions <b>DH_get_1024_160()</b>, <b>DH_get_2048_224()</b> and <b>DH_get_2048_256()</b> were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
