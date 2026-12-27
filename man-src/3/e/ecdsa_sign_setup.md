---
title: "ECDSA_sign_setup(3)"
name: "ecdsa_sign_setup"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ecdsa_sign_setup/"
description: "ECDSA_size, ECDSA_sign, ECDSA_do_sign, ECDSA_verify, ECDSA_do_verify, ECDSA_sign_setup, ECDSA_sign_ex, ECDSA_do_sign_ex – deprecated low-level elliptic curve digital signature algorithm (ECDSA) functions"
---

<p>ECDSA_size, ECDSA_sign, ECDSA_do_sign, ECDSA_verify, ECDSA_do_verify, ECDSA_sign_setup, ECDSA_sign_ex, ECDSA_do_sign_ex – deprecated low-level elliptic curve digital signature algorithm (ECDSA) functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ecdsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int ECDSA_size(const EC_KEY *eckey);
 int ECDSA_sign(int type, const unsigned char *dgst, int dgstlen,
                unsigned char *sig, unsigned int *siglen, EC_KEY *eckey);
 ECDSA_SIG *ECDSA_do_sign(const unsigned char *dgst, int dgst_len,
                          EC_KEY *eckey);
 int ECDSA_verify(int type, const unsigned char *dgst, int dgstlen,
                  const unsigned char *sig, int siglen, EC_KEY *eckey);
 int ECDSA_do_verify(const unsigned char *dgst, int dgst_len,
                     const ECDSA_SIG *sig, EC_KEY* eckey);
 ECDSA_SIG *ECDSA_do_sign_ex(const unsigned char *dgst, int dgstlen,
                             const BIGNUM *kinv, const BIGNUM *rp,
                             EC_KEY *eckey);
 int ECDSA_sign_setup(EC_KEY *eckey, BN_CTX *ctx, BIGNUM **kinv, BIGNUM **rp);
 int ECDSA_sign_ex(int type, const unsigned char *dgst, int dgstlen,
                   unsigned char *sig, unsigned int *siglen,
                   const BIGNUM *kinv, const BIGNUM *rp, EC_KEY *eckey);</code></pre><h2>DESCRIPTION</h2>
<p>See <b>ECDSA_SIG_new</b>(3) for a description of the <b>ECDSA_SIG</b> object.</p>
<p>See <b>i2d_ECDSA_SIG</b>(3) and <b>d2i_ECDSA_SIG</b>(3) for information about encoding and decoding ECDSA signatures to/from DER.</p>
<p>All of the functions described below are deprecated. Applications should use the higher level <b>EVP</b> interface such as <b>EVP_DigestSignInit</b>(3) or <b>EVP_DigestVerifyInit</b>(3) instead.</p>
<p><b>ECDSA_size()</b> returns the maximum length of a DER encoded ECDSA signature created with the private EC key <i>eckey</i>. To obtain the actual signature size use <b>EVP_PKEY_sign</b>(3) with a NULL <i>sig</i> parameter.</p>
<p><b>ECDSA_sign()</b> computes a digital signature of the <i>dgstlen</i> bytes hash value <i>dgst</i> using the private EC key <i>eckey</i>. The DER encoded signatures is stored in <i>sig</i> and its length is returned in <i>siglen</i>. Note: <i>sig</i> must point to ECDSA_size(eckey) bytes of memory. The parameter <i>type</i> is currently ignored. <b>ECDSA_sign()</b> is wrapper function for <b>ECDSA_sign_ex()</b> with <i>kinv</i> and <i>rp</i> set to NULL.</p>
<p><b>ECDSA_do_sign()</b> is similar to <b>ECDSA_sign()</b> except the signature is returned as a newly allocated <b>ECDSA_SIG</b> structure (or NULL on error). <b>ECDSA_do_sign()</b> is a wrapper function for <b>ECDSA_do_sign_ex()</b> with <i>kinv</i> and <i>rp</i> set to NULL.</p>
<p><b>ECDSA_verify()</b> verifies that the signature in <i>sig</i> of size <i>siglen</i> is a valid ECDSA signature of the hash value <i>dgst</i> of size <i>dgstlen</i> using the public key <i>eckey</i>. The parameter <i>type</i> is ignored.</p>
<p><b>ECDSA_do_verify()</b> is similar to <b>ECDSA_verify()</b> except the signature is presented in the form of a pointer to an <b>ECDSA_SIG</b> structure.</p>
<p>The remaining functions utilise the internal <i>kinv</i> and <i>r</i> values used during signature computation. Most applications will never need to call these.</p>
<p><b>ECDSA_sign_setup()</b> may be used to precompute parts of the signing operation. <i>eckey</i> is the private EC key and <i>ctx</i> is a pointer to <b>BN_CTX</b> structure (or NULL). The precomputed values or returned in <i>kinv</i> and <i>rp</i> and can be used in a later call to <b>ECDSA_sign_ex()</b> or <b>ECDSA_do_sign_ex()</b>.</p>
<p><b>ECDSA_sign_ex()</b> computes a digital signature of the <i>dgstlen</i> bytes hash value <i>dgst</i> using the private EC key <i>eckey</i> and the optional pre-computed values <i>kinv</i> and <i>rp</i>. The DER encoded signature is stored in <i>sig</i> and its length is returned in <i>siglen</i>. Note: <i>sig</i> must point to ECDSA_size(eckey) bytes of memory. The parameter <i>type</i> is ignored.</p>
<p><b>ECDSA_do_sign_ex()</b> is similar to <b>ECDSA_sign_ex()</b> except the signature is returned as a newly allocated <b>ECDSA_SIG</b> structure (or NULL on error).</p> <h2>RETURN VALUES</h2>
<p><b>ECDSA_size()</b> returns the maximum length signature or 0 on error.</p>
<p><b>ECDSA_sign()</b>, <b>ECDSA_sign_ex()</b> and <b>ECDSA_sign_setup()</b> return 1 if successful or 0 on error.</p>
<p><b>ECDSA_do_sign()</b> and <b>ECDSA_do_sign_ex()</b> return a pointer to an allocated <b>ECDSA_SIG</b> structure or NULL on error.</p>
<p><b>ECDSA_verify()</b> and <b>ECDSA_do_verify()</b> return 1 for a valid signature, 0 for an invalid signature and -1 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>EXAMPLES</h2>
<p>Creating an ECDSA signature of a given SHA-256 hash value using the named curve prime256v1 (aka P-256). This example uses deprecated functionality. See &quot;DESCRIPTION&quot;.</p>
<p>First step: create an EC_KEY object (note: this part is <b>not</b> ECDSA specific)</p>

<pre> int ret;
 ECDSA_SIG *sig;
 EC_KEY *eckey;
 eckey = EC_KEY_new_by_curve_name(NID_X9_62_prime256v1);
 if (eckey == NULL)
     /* error */
 if (EC_KEY_generate_key(eckey) == 0)
     /* error */
</pre>
<p>Second step: compute the ECDSA signature of a SHA-256 hash value using <b>ECDSA_do_sign()</b>:</p>

<pre> sig = ECDSA_do_sign(digest, 32, eckey);
 if (sig == NULL)
     /* error */
</pre>
<p>or using <b>ECDSA_sign()</b>:</p>

<pre> unsigned char *buffer, *pp;
 int buf_len;
 buf_len = ECDSA_size(eckey);
 buffer = OPENSSL_malloc(buf_len);
 pp = buffer;
 if (ECDSA_sign(0, dgst, dgstlen, pp, &amp;buf_len, eckey) == 0)
     /* error */
</pre>
<p>Third step: verify the created ECDSA signature using <b>ECDSA_do_verify()</b>:</p>

<pre> ret = ECDSA_do_verify(digest, 32, sig, eckey);
</pre>
<p>or using <b>ECDSA_verify()</b>:</p>

<pre> ret = ECDSA_verify(0, digest, 32, buffer, buf_len, eckey);
</pre>
<p>and finally evaluate the return value:</p>

<pre> if (ret == 1)
     /* signature ok */
 else if (ret == 0)
     /* incorrect signature */
 else
     /* error */
</pre> <h2>CONFORMING TO</h2>
<p>ANSI X9.62, US Federal Information Processing Standard FIPS186-2 (Digital Signature Standard, DSS)</p> <h2>SEE ALSO</h2>
<p><b>EC_KEY_new</b>(3), <b>EVP_DigestSignInit</b>(3), <b>EVP_DigestVerifyInit</b>(3), <b>EVP_PKEY_sign</b>(3) <b>i2d_ECDSA_SIG</b>(3), <b>d2i_ECDSA_SIG</b>(3)</p> <h2>HISTORY</h2>
<p>All functionality described here was deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
