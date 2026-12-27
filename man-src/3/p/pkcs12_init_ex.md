---
title: "PKCS12_init_ex(3)"
name: "pkcs12_init_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_init_ex/"
description: "PKCS12_init, PKCS12_init_ex – Create a new empty PKCS#12 structure"
---

<p>PKCS12_init, PKCS12_init_ex – Create a new empty PKCS#12 structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 PKCS12 *PKCS12_init(int mode);
 PKCS12 *PKCS12_init_ex(int mode, OSSL_LIB_CTX *ctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_init()</b> creates an empty PKCS#12 structure. Any PKCS#7 authSafes added to this structure are enclosed first within a single PKCS#7 contentInfo of type <i>mode</i>. Currently the only supported type is <b>NID_pkcs7_data</b>.</p>
<p><b>PKCS12_init_ex()</b> creates an empty PKCS#12 structure and assigns the supplied <i>ctx</i> and <i>propq</i> to be used to select algorithm implementations for operations performed on the <b>PKCS12</b> object.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_init()</b> and <b>PKCS12_init_ex()</b> return a valid <b>PKCS12</b> structure or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>d2i_PKCS12</b>(3), <b>PKCS12_create</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p><b>PKCS12_init_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
