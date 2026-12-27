---
title: "OSSL_STORE_attach(3)"
name: "ossl_store_attach"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_store_attach/"
description: "OSSL_STORE_attach – Functions to read objects from a BIO"
---

<p>OSSL_STORE_attach – Functions to read objects from a BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/store.h&gt;
 OSSL_STORE_CTX *OSSL_STORE_attach(BIO *bio, const char *scheme,
                                   OSSL_LIB_CTX *libctx, const char *propq,
                                   const UI_METHOD *ui_method, void *ui_data,
                                   const OSSL_PARAM params[],
                                   OSSL_STORE_post_process_info_fn post_process,
                                   void *post_process_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_STORE_attach()</b> works like <b>OSSL_STORE_open</b>(3), except it takes a <b>BIO</b> <i>bio</i> instead of a <i>uri</i>, along with a <i>scheme</i> to determine what loader should be used to process the data. The reference count of the <b>BIO</b> object is increased by 1 if the call is successful.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_STORE_attach()</b> returns a pointer to a <b>OSSL_STORE_CTX</b> on success, or NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>ossl_store</b>(7), <b>OSSL_STORE_open</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_STORE_attach()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
