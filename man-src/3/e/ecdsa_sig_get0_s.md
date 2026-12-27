---
title: "ECDSA_SIG_get0_s(3)"
name: "ecdsa_sig_get0_s"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ecdsa_sig_get0_s/"
description: "ECDSA_SIG_new, ECDSA_SIG_free, ECDSA_SIG_get0, ECDSA_SIG_get0_r, ECDSA_SIG_get0_s, ECDSA_SIG_set0 – Functions for creating, destroying and manipulating ECDSA_SIG objects"
---

<p>ECDSA_SIG_new, ECDSA_SIG_free, ECDSA_SIG_get0, ECDSA_SIG_get0_r, ECDSA_SIG_get0_s, ECDSA_SIG_set0 – Functions for creating, destroying and manipulating ECDSA_SIG objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ecdsa.h&gt;
 ECDSA_SIG *ECDSA_SIG_new(void);
 void ECDSA_SIG_free(ECDSA_SIG *sig);
 void ECDSA_SIG_get0(const ECDSA_SIG *sig, const BIGNUM **pr, const BIGNUM **ps);
 const BIGNUM *ECDSA_SIG_get0_r(const ECDSA_SIG *sig);
 const BIGNUM *ECDSA_SIG_get0_s(const ECDSA_SIG *sig);
 int ECDSA_SIG_set0(ECDSA_SIG *sig, BIGNUM *r, BIGNUM *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>ECDSA_SIG</b> is an opaque structure consisting of two BIGNUMs for the <i>r</i> and <i>s</i> value of an Elliptic Curve Digital Signature Algorithm (ECDSA) signature (see FIPS186-4 or X9.62). The <b>ECDSA_SIG</b> object was mainly used by the deprecated low level functions described in <b>ECDSA_sign</b>(3), it is still required in order to be able to set or get the values of <i>r</i> and <i>s</i> into or from a signature. This is mainly used for testing purposes as shown in the &quot;EXAMPLES&quot;.</p>
<p><b>ECDSA_SIG_new()</b> allocates an empty <b>ECDSA_SIG</b> structure. Note: before OpenSSL 1.1.0, the <i>r</i> and <i>s</i> components were initialised.</p>
<p><b>ECDSA_SIG_free()</b> frees the <b>ECDSA_SIG</b> structure <i>sig</i>. If the argument is NULL, nothing is done.</p>
<p><b>ECDSA_SIG_get0()</b> returns internal pointers the <i>r</i> and <i>s</i> values contained in <i>sig</i> and stores them in <i>*pr</i> and <i>*ps</i>, respectively. The pointer <i>pr</i> or <i>ps</i> can be NULL, in which case the corresponding value is not returned.</p>
<p>The values <i>r</i>, <i>s</i> can also be retrieved separately by the corresponding function <b>ECDSA_SIG_get0_r()</b> and <b>ECDSA_SIG_get0_s()</b>, respectively.</p>
<p>Non-NULL <i>r</i> and <i>s</i> values can be set on the <i>sig</i> by calling <b>ECDSA_SIG_set0()</b>. Calling this function transfers the memory management of the values to the <b>ECDSA_SIG</b> object, and therefore the values that have been passed in should not be freed by the caller.</p>
<p>See <b>i2d_ECDSA_SIG</b>(3) and <b>d2i_ECDSA_SIG</b>(3) for information about encoding and decoding ECDSA signatures to/from DER.</p> <h2>RETURN VALUES</h2>
<p><b>ECDSA_SIG_new()</b> returns NULL if the allocation fails.</p>
<p><b>ECDSA_SIG_set0()</b> returns 1 on success or 0 on failure.</p>
<p><b>ECDSA_SIG_get0_r()</b> and <b>ECDSA_SIG_get0_s()</b> return the corresponding value, or NULL if it is unset.</p> <h2>EXAMPLES</h2>
<p>Extract signature <i>r</i> and <i>s</i> values from a ECDSA <i>signature</i> of size <i>signaturelen</i>:</p>

<pre> ECDSA_SIG *obj;
 const BIGNUM *r, *s;
 /* Load a signature into the ECDSA_SIG object */
 obj = d2i_ECDSA_SIG(NULL, &amp;signature, signaturelen);
 if (obj == NULL)
     /* error */
 r = ECDSA_SIG_get0_r(obj);
 s = ECDSA_SIG_get0_s(obj);
 if (r == NULL || s == NULL)
     /* error */
 /* Use BN_bn2binpad() here to convert to r and s into byte arrays */
 /*
  * Do not try to access I&lt;r&gt; or I&lt;s&gt; after calling ECDSA_SIG_free(),
  * as they are both freed by this call.
  */
 ECDSA_SIG_free(obj);
</pre>
<p>Convert <i>r</i> and <i>s</i> byte arrays into an ECDSA_SIG <i>signature</i> of size <i>signaturelen</i>:</p>

<pre> ECDSA_SIG *obj = NULL;
 unsigned char *signature = NULL;
 size_t signaturelen;
 BIGNUM *rbn = NULL, *sbn = NULL;
 obj = ECDSA_SIG_new();
 if (obj == NULL)
     /* error */
 rbn = BN_bin2bn(r, rlen, NULL);
 sbn = BN_bin2bn(s, slen, NULL);
 if (rbn == NULL || sbn == NULL)
     /* error */
 if (!ECDSA_SIG_set0(obj, rbn, sbn))
     /* error */
 /* Set these to NULL since they are now owned by obj */
 rbn = sbn = NULL;
 signaturelen = i2d_ECDSA_SIG(obj, &amp;signature);
 if (signaturelen &lt;= 0)
     /* error */
 /*
  * This signature could now be passed to L&lt;EVP_DigestVerify(3)&gt;
  * or L&lt;EVP_DigestVerifyFinal(3)&gt;
  */
 BN_free(rbn);
 BN_free(sbn);
 OPENSSL_free(signature);
 ECDSA_SIG_free(obj);
</pre> <h2>CONFORMING TO</h2>
<p>ANSI X9.62, US Federal Information Processing Standard FIPS186-4 (Digital Signature Standard, DSS)</p> <h2>SEE ALSO</h2>
<p><b>EC_KEY_new</b>(3), <b>EVP_DigestSignInit</b>(3), <b>EVP_DigestVerifyInit</b>(3), <b>EVP_PKEY_sign</b>(3) <b>i2d_ECDSA_SIG</b>(3), <b>d2i_ECDSA_SIG</b>(3), <b>ECDSA_sign</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
