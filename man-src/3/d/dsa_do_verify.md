---
title: "DSA_do_verify(3)"
name: "dsa_do_verify"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_do_verify/"
description: "DSA_do_sign, DSA_do_verify – raw DSA signature operations"
---

<p>DSA_do_sign, DSA_do_verify – raw DSA signature operations</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> DSA_SIG *DSA_do_sign(const unsigned char *dgst, int dlen, DSA *dsa);
 int DSA_do_verify(const unsigned char *dgst, int dgst_len,
                   DSA_SIG *sig, DSA *dsa);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_sign_init</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify_init</b>(3) and <b>EVP_PKEY_verify</b>(3).</p>
<p><b>DSA_do_sign()</b> computes a digital signature on the <b>len</b> byte message digest <b>dgst</b> using the private key <b>dsa</b> and returns it in a newly allocated <b>DSA_SIG</b> structure.</p>
<p><b>DSA_sign_setup</b>(3) may be used to precompute part of the signing operation in case signature generation is time-critical.</p>
<p><b>DSA_do_verify()</b> verifies that the signature <b>sig</b> matches a given message digest <b>dgst</b> of size <b>len</b>. <b>dsa</b> is the signer's public key.</p> <h2>RETURN VALUES</h2>
<p><b>DSA_do_sign()</b> returns the signature, NULL on error. <b>DSA_do_verify()</b> returns 1 for a valid signature, 0 for an incorrect signature and -1 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>DSA_new</b>(3), <b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>DSA_SIG_new</b>(3), <b>DSA_sign</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
