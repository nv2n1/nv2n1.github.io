---
title: "SSL_get_rbio(3)"
name: "ssl_get_rbio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_rbio/"
description: "SSL_get_rbio, SSL_get_wbio – get BIO linked to an SSL object"
---

<p>SSL_get_rbio, SSL_get_wbio – get BIO linked to an SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 BIO *SSL_get_rbio(SSL *ssl);
 BIO *SSL_get_wbio(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_rbio()</b> and <b>SSL_get_wbio()</b> return pointers to the BIOs for the read or the write channel, which can be different. The reference count of the BIO is not incremented.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>NULL</dt> 
<dd>No BIO was connected to the SSL object</dd> 
<dt>Any other pointer</dt> 
<dd>The BIO linked to <b>ssl</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>SSL_set_bio</b>(3), <b>ssl</b>(7) , <b>bio</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
