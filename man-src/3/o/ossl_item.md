---
title: "OSSL_ITEM(3)"
name: "ossl_item"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_item/"
description: "OSSL_ITEM – OpenSSL Core type for generic itemized data"
---

<p>OSSL_ITEM – OpenSSL Core type for generic itemized data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/core.h&gt;
 typedef struct ossl_item_st OSSL_ITEM;
 struct ossl_item_st {
     unsigned int id;
     void *ptr;
 };</code></pre><h2>DESCRIPTION</h2>
<p>This type is a tuple of integer and pointer. It's a generic type used as a generic descriptor, its exact meaning being defined by how it's used. Arrays of this type are passed between the OpenSSL libraries and the providers, and must be terminated with a tuple where the integer is zero and the pointer NULL.</p>
<p>This is currently mainly used for the return value of the provider's error reason strings array, see &quot;Provider Functions&quot; in <b>provider-base</b>(7).</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>provider-base</b>(7), <b>openssl-core.h</b>(7)</p> <h2>HISTORY</h2>
<p><b>OSSL_ITEM</b> was added in OpenSSL 3.0</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
