---
title: "DSA_sign_setup(3)"
name: "dsa_sign_setup"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_sign_setup/"
description: "DSA_sign, DSA_sign_setup, DSA_verify – DSA signatures"
---

<p>DSA_sign, DSA_sign_setup, DSA_verify – DSA signatures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DSA_sign(int type, const unsigned char *dgst, int len,
              unsigned char *sigret, unsigned int *siglen, DSA *dsa);
 int DSA_sign_setup(DSA *dsa, BN_CTX *ctx, BIGNUM **kinvp, BIGNUM **rp);
 int DSA_verify(int type, const unsigned char *dgst, int len,
                unsigned char *sigbuf, int siglen, DSA *dsa);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_sign_init</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify_init</b>(3) and <b>EVP_PKEY_verify</b>(3).</p>
<p><b>DSA_sign()</b> computes a digital signature on the <b>len</b> byte message digest <b>dgst</b> using the private key <b>dsa</b> and places its ASN.1 DER encoding at <b>sigret</b>. The length of the signature is places in *<b>siglen</b>. <b>sigret</b> must point to DSA_size(<b>dsa</b>) bytes of memory.</p>
<p><b>DSA_sign_setup()</b> is defined only for backward binary compatibility and should not be used. Since OpenSSL 1.1.0 the DSA type is opaque and the output of <b>DSA_sign_setup()</b> cannot be used anyway: calling this function will only cause overhead, and does not affect the actual signature (pre-)computation.</p>
<p><b>DSA_verify()</b> verifies that the signature <b>sigbuf</b> of size <b>siglen</b> matches a given message digest <b>dgst</b> of size <b>len</b>. <b>dsa</b> is the signer's public key.</p>
<p>The <b>type</b> parameter is ignored.</p>
<p>The random generator must be seeded when <b>DSA_sign()</b> (or <b>DSA_sign_setup()</b>) is called. If the automatic seeding or reseeding of the OpenSSL CSPRNG fails due to external circumstances (see <b>RAND</b>(7)), the operation will fail.</p> <h2>RETURN VALUES</h2>
<p><b>DSA_sign()</b> and <b>DSA_sign_setup()</b> return 1 on success, 0 on error. <b>DSA_verify()</b> returns 1 for a valid signature, 0 for an incorrect signature and -1 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>CONFORMING TO</h2>
<p>US Federal Information Processing Standard FIPS186-4 (Digital Signature Standard, DSS), ANSI X9.30</p> <h2>SEE ALSO</h2>
<p><b>DSA_new</b>(3), <b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>DSA_do_sign</b>(3), <b>RAND</b>(7)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
