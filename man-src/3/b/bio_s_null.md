---
title: "BIO_s_null(3)"
name: "bio_s_null"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_s_null/"
description: "BIO_s_null – null data sink"
---

<p>BIO_s_null – null data sink</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_s_null(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_null()</b> returns the null sink BIO method. Data written to the null sink is discarded, reads return EOF.</p> <h2>NOTES</h2>
<p>A null sink BIO behaves in a similar manner to the Unix /dev/null device.</p>
<p>A null bio can be placed on the end of a chain to discard any data passed through it.</p>
<p>A null sink is useful if, for example, an application wishes to digest some data by writing through a digest bio but not send the digested data anywhere. Since a BIO chain must normally include a source/sink BIO this can be achieved by adding a null sink BIO to the end of the chain</p> <h2>RETURN VALUES</h2>
<p><b>BIO_s_null()</b> returns the null sink BIO method.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
