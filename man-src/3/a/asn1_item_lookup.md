---
title: "ASN1_ITEM_lookup(3)"
name: "asn1_item_lookup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_item_lookup/"
description: "ASN1_ITEM_lookup, ASN1_ITEM_get – lookup ASN.1 structures"
---

<p>ASN1_ITEM_lookup, ASN1_ITEM_get – lookup ASN.1 structures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 const ASN1_ITEM *ASN1_ITEM_lookup(const char *name);
 const ASN1_ITEM *ASN1_ITEM_get(size_t i);</code></pre><h2>DESCRIPTION</h2>
<p><b>ASN1_ITEM_lookup()</b> returns the <b>ASN1_ITEM</b> named <i>name</i>.</p>
<p><b>ASN1_ITEM_get()</b> returns the <b>ASN1_ITEM</b> with index <i>i</i>. This function returns NULL if the index <i>i</i> is out of range.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_ITEM_lookup()</b> and <b>ASN1_ITEM_get()</b> return a valid <b>ASN1_ITEM</b> structure or NULL if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
