---
title: "BIO_f_null(3)"
name: "bio_f_null"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_f_null/"
description: "BIO_f_null – null filter"
---

<p>BIO_f_null – null filter</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_f_null(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_f_null()</b> returns the null filter BIO method. This is a filter BIO that does nothing.</p>
<p>All requests to a null filter BIO are passed through to the next BIO in the chain: this means that a BIO chain containing a null filter BIO behaves just as though the BIO was not there.</p> <h2>NOTES</h2>
<p>As may be apparent a null filter BIO is not particularly useful.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_f_null()</b> returns the null filter BIO method.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
