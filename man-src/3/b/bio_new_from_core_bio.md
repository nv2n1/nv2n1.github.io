---
title: "BIO_new_from_core_bio(3)"
name: "bio_new_from_core_bio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_new_from_core_bio/"
description: "BIO_s_core, BIO_new_from_core_bio – OSSL_CORE_BIO functions"
---

<p>BIO_s_core, BIO_new_from_core_bio – OSSL_CORE_BIO functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_s_core(void);
 BIO *BIO_new_from_core_bio(OSSL_LIB_CTX *libctx, OSSL_CORE_BIO *corebio);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_core()</b> returns the core BIO method function.</p>
<p>A core BIO is treated as source/sink BIO which communicates to some external BIO. This is primarily useful to provider authors. A number of calls from libcrypto into a provider supply an OSSL_CORE_BIO parameter. This represents a BIO within libcrypto, but cannot be used directly by a provider. Instead it should be wrapped using a <b>BIO_s_core()</b>.</p>
<p>Once a BIO is constructed based on <b>BIO_s_core()</b>, the associated OSSL_CORE_BIO object should be set on it using <b>BIO_set_data</b>(3). Note that the BIO will only operate correctly if it is associated with a library context constructed using <b>OSSL_LIB_CTX_new_from_dispatch</b>(3). To associate the BIO with a library context construct it using <b>BIO_new_ex</b>(3).</p>
<p><b>BIO_new_from_core_bio()</b> is a convenience function that constructs a new BIO based on <b>BIO_s_core()</b> and that is associated with the given library context. It then also sets the OSSL_CORE_BIO object on the BIO using <b>BIO_set_data</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>BIO_s_core()</b> return a core BIO <b>BIO_METHOD</b> structure.</p>
<p><b>BIO_new_from_core_bio()</b> returns a BIO structure on success or NULL on failure. A failure will most commonly be because the library context was not constructed using <b>OSSL_LIB_CTX_new_from_dispatch</b>(3).</p> <h2>HISTORY</h2>
<p><b>BIO_s_core()</b> and <b>BIO_new_from_core_bio()</b> were added in OpenSSL 3.0.</p> <h2>EXAMPLES</h2>
<p>Create a core BIO and write some data to it:</p>

<pre> int some_function(OSSL_LIB_CTX *libctx, OSSL_CORE_BIO *corebio) {
     BIO *cbio = BIO_new_from_core_bio(libctx, corebio);
     if (cbio == NULL)
         return 0;
     BIO_puts(cbio, &quot;Hello World\n&quot;);
     BIO_free(cbio);
     return 1;
 }
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
