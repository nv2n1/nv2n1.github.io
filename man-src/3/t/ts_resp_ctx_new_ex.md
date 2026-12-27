---
title: "TS_RESP_CTX_new_ex(3)"
name: "ts_resp_ctx_new_ex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_resp_ctx_new_ex/"
description: "TS_RESP_CTX_new_ex, TS_RESP_CTX_new, TS_RESP_CTX_free – Timestamp response context object creation"
---

<p>TS_RESP_CTX_new_ex, TS_RESP_CTX_new, TS_RESP_CTX_free – Timestamp response context object creation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ts.h&gt;
 TS_RESP_CTX *TS_RESP_CTX_new_ex(OSSL_LIB_CTX *libctx, const char *propq);
 TS_RESP_CTX *TS_RESP_CTX_new(void);
 void TS_RESP_CTX_free(TS_RESP_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a response context that can be used for generating responses.</p>
<p><b>TS_RESP_CTX_new_ex()</b> allocates and initializes a TS_RESP_CTX structure with a library context of <i>libctx</i> and a property query of <i>propq</i>. The library context and property query can be used to select which providers supply the fetched algorithms.</p>
<p><b>TS_RESP_CTX_new()</b> is similar to <b>TS_RESP_CTX_new_ex()</b> but sets the library context and property query to NULL. This results in the default (NULL) library context being used for any operations requiring algorithm fetches.</p>
<p><b>TS_RESP_CTX_free()</b> frees the <b>TS_RESP_CTX</b> object <i>ctx</i>. If the argument is NULL, nothing is done.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>TS_RESP_CTX_new_ex()</b> and <b>TS_RESP_CTX_new()</b> return NULL, otherwise it returns a pointer to the newly allocated structure.</p> <h2>HISTORY</h2>
<p>The function <b>TS_RESP_CTX_new_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
