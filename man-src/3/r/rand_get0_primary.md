---
title: "RAND_get0_primary(3)"
name: "rand_get0_primary"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_get0_primary/"
description: "RAND_get0_primary, RAND_get0_public, RAND_get0_private, RAND_set0_public, RAND_set0_private – get access to the global EVP_RAND_CTX instances"
---

<p>RAND_get0_primary, RAND_get0_public, RAND_get0_private, RAND_set0_public, RAND_set0_private – get access to the global EVP_RAND_CTX instances</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;
 EVP_RAND_CTX *RAND_get0_primary(OSSL_LIB_CTX *ctx);
 EVP_RAND_CTX *RAND_get0_public(OSSL_LIB_CTX *ctx);
 EVP_RAND_CTX *RAND_get0_private(OSSL_LIB_CTX *ctx);
 int RAND_set0_public(OSSL_LIB_CTX *ctx, EVP_RAND_CTX *rand);
 int RAND_set0_private(OSSL_LIB_CTX *ctx, EVP_RAND_CTX *rand);</code></pre><h2>DESCRIPTION</h2>
<p>The default RAND API implementation (<b>RAND_OpenSSL()</b>) utilizes three shared DRBG instances which are accessed via the RAND API:</p>
<p>The <i>public</i> and <i>private</i> DRBG are thread-local instances, which are used by <b>RAND_bytes()</b> and <b>RAND_priv_bytes()</b>, respectively. The <i>primary</i> DRBG is a global instance, which is not intended to be used directly, but is used internally to reseed the other two instances.</p>
<p>The three get functions provide access to the shared DRBG instances.</p>
<p>The two set functions allow the public and private DRBG instances to be replaced by another random number generator.</p> <h2>RETURN VALUES</h2>
<p><b>RAND_get0_primary()</b> returns a pointer to the <i>primary</i> DRBG instance for the given OSSL_LIB_CTX <b>ctx</b>.</p>
<p><b>RAND_get0_public()</b> returns a pointer to the <i>public</i> DRBG instance for the given OSSL_LIB_CTX <b>ctx</b>.</p>
<p><b>RAND_get0_private()</b> returns a pointer to the <i>private</i> DRBG instance for the given OSSL_LIB_CTX <b>ctx</b>.</p>
<p><b>RAND_set0_public()</b> and <b>RAND_set0_private()</b> return 1 on success and 0 on error.</p> <h2>NOTES</h2>
<p>It is not thread-safe to access the <i>primary</i> DRBG instance. The <i>public</i> and <i>private</i> DRBG instance can be accessed safely, because they are thread-local. Note however, that changes to these two instances apply only to the current thread.</p>
<p>For that reason it is recommended not to change the settings of these three instances directly. Instead, an application should change the default settings for new DRBG instances at initialization time, before creating additional threads.</p>
<p>During initialization, it is possible to change the reseed interval and reseed time interval. It is also possible to exchange the reseeding callbacks entirely.</p>
<p>To set the type of DRBG that will be instantiated, use the <b>RAND_set_DRBG_type</b>(3) call before accessing the random number generation infrastructure.</p>
<p>The two set functions, operate on the current thread. If you want to use the same random number generator across all threads, each thread must individually call the set functions.</p> <h2>SEE ALSO</h2>
<p><b>EVP_RAND</b>(3), <b>RAND_set_DRBG_type</b>(3)</p> <h2>HISTORY</h2>
<p><b>RAND_set0_public()</b> and <b>RAND_set0_private()</b> were added in OpenSSL 3.1.</p>
<p>The remaining functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
