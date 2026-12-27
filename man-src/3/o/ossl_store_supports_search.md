---
title: "OSSL_STORE_supports_search(3)"
name: "ossl_store_supports_search"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_store_supports_search/"
description: "OSSL_STORE_expect, OSSL_STORE_supports_search, OSSL_STORE_find – Specify what object type is expected"
---

<p>OSSL_STORE_expect, OSSL_STORE_supports_search, OSSL_STORE_find – Specify what object type is expected</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/store.h&gt;
 int OSSL_STORE_expect(OSSL_STORE_CTX *ctx, int expected_type);
 int OSSL_STORE_supports_search(OSSL_STORE_CTX *ctx, int criterion_type);
 int OSSL_STORE_find(OSSL_STORE_CTX *ctx, OSSL_STORE_SEARCH *search);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_STORE_expect()</b> helps applications filter what <b>OSSL_STORE_load()</b> returns by specifying a <b>OSSL_STORE_INFO</b> type. By default, no expectations on the types of objects to be loaded are made. <i>expected_type</i> may be 0 to indicate explicitly that no expectation is made, or it may be any of the known object types (see &quot;SUPPORTED OBJECTS&quot; in <b>OSSL_STORE_INFO</b>(3)) except for <b>OSSL_STORE_INFO_NAME</b>. For example, if &quot;file:/foo/bar/store.pem&quot; contains several objects of different type and only certificates are interesting, the application can simply say that it expects the type <b>OSSL_STORE_INFO_CERT</b>.</p>
<p><b>OSSL_STORE_find()</b> helps applications specify a criterion for a more fine grained search of objects.</p>
<p><b>OSSL_STORE_supports_search()</b> checks if the loader of the given OSSL_STORE context supports the given search type. See &quot;SUPPORTED CRITERION TYPES&quot; in <b>OSSL_STORE_SEARCH</b>(3) for information on the supported search criterion types.</p>
<p><b>OSSL_STORE_expect()</b> and OSSL_STORE_find <i>must</i> be called before the first <b>OSSL_STORE_load()</b> of a given session, or they will fail.</p> <h2>NOTES</h2>
<p>If a more elaborate filter is required by the application, a better choice would be to use a post-processing function. See <b>OSSL_STORE_open</b>(3) for more information.</p>
<p>However, some loaders may take advantage of the knowledge of an expected type to make object retrieval more efficient, so if a single type is expected, this method is usually preferable.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_STORE_expect()</b> returns 1 on success, or 0 on failure.</p>
<p><b>OSSL_STORE_supports_search()</b> returns 1 if the criterion is supported, or 0 otherwise.</p>
<p><b>OSSL_STORE_find()</b> returns 1 on success, or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>ossl_store</b>(7), <b>OSSL_STORE_INFO</b>(3), <b>OSSL_STORE_SEARCH</b>(3), <b>OSSL_STORE_load</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_STORE_expect()</b>, <b>OSSL_STORE_supports_search()</b> and <b>OSSL_STORE_find()</b> were added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
