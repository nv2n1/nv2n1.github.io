---
title: "ASN1_item_new_ex(3)"
name: "asn1_item_new_ex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_item_new_ex/"
description: "ASN1_item_new_ex, ASN1_item_new – create new ASN.1 values"
---

<p>ASN1_item_new_ex, ASN1_item_new – create new ASN.1 values</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 ASN1_VALUE *ASN1_item_new_ex(const ASN1_ITEM *it, OSSL_LIB_CTX *libctx,
                              const char *propq);
 ASN1_VALUE *ASN1_item_new(const ASN1_ITEM *it);</code></pre><h2>DESCRIPTION</h2>
<p><b>ASN1_item_new_ex()</b> creates a new <b>ASN1_VALUE</b> structure based on the <b>ASN1_ITEM</b> template given in the <i>it</i> parameter. If any algorithm fetches are required during the process then they will use the <b>OSSL_LIB_CTX</b> provided in the <i>libctx</i> parameter and the property query string in <i>propq</i>. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for more information about algorithm fetching.</p>
<p><b>ASN1_item_new()</b> is the same as <b>ASN1_item_new_ex()</b> except that the default <b>OSSL_LIB_CTX</b> is used (i.e. NULL) and with a NULL property query string.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_item_new_ex()</b> and <b>ASN1_item_new()</b> return a pointer to the newly created <b>ASN1_VALUE</b> or NULL on error.</p> <h2>HISTORY</h2>
<p>The function <b>ASN1_item_new_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
