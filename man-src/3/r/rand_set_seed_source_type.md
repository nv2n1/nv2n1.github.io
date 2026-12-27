---
title: "RAND_set_seed_source_type(3)"
name: "rand_set_seed_source_type"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_set_seed_source_type/"
description: "RAND_set_DRBG_type, RAND_set_seed_source_type – specify the global random number generator types"
---

<p>RAND_set_DRBG_type, RAND_set_seed_source_type – specify the global random number generator types</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;
 int RAND_set_DRBG_type(OSSL_LIB_CTX *ctx, const char *drbg, const char *propq,
                        const char *cipher, const char *digest);
 int RAND_set_seed_source_type(OSSL_LIB_CTX *ctx, const char *seed,
                               const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>RAND_set_DRBG_type()</b> specifies the random bit generator that will be used within the library context <i>ctx</i>. A generator of name <i>drbg</i> with properties <i>propq</i> will be fetched. It will be instantiated with either <i>cipher</i> or <i>digest</i> as its underlying cryptographic algorithm. This specifies the type that will be used for the primary, public and private random instances.</p>
<p><b>RAND_set_seed_source_type()</b> specifies the seed source that will be used within the library context <i>ctx</i>. The seed source of name <i>seed</i> with properties <i>propq</i> will be fetched and used to seed the primary random bit generator.</p> <h2>RETURN VALUES</h2>
<p>These function return 1 on success and 0 on failure.</p> <h2>NOTES</h2>
<p>These functions must be called before the random bit generators are first created in the library context. They will return an error if the call is made too late.</p>
<p>The default DRBG is &quot;CTR-DRBG&quot; using the &quot;AES-256-CTR&quot; cipher.</p>
<p>The default seed source can be configured when OpenSSL is compiled by setting <b>-DOPENSSL_DEFAULT_SEED_SRC=SEED-SRC</b>. If not set then &quot;SEED-SRC&quot; is used.</p> <h2>EXAMPLES</h2>
<pre> unsigned char bytes[100];
 RAND_set_seed_source_type(NULL, &quot;JITTER&quot;, NULL);
 RAND_bytes(bytes, 100);
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_RAND</b>(3), <b>RAND_get0_primary</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
