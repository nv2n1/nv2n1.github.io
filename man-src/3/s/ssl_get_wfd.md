---
title: "SSL_get_wfd(3)"
name: "ssl_get_wfd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_wfd/"
description: "SSL_get_fd, SSL_get_rfd, SSL_get_wfd – get file descriptor linked to an SSL object"
---

<p>SSL_get_fd, SSL_get_rfd, SSL_get_wfd – get file descriptor linked to an SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_get_fd(const SSL *ssl);
 int SSL_get_rfd(const SSL *ssl);
 int SSL_get_wfd(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_fd()</b> returns the file descriptor which is linked to <b>ssl</b>. <b>SSL_get_rfd()</b> and <b>SSL_get_wfd()</b> return the file descriptors for the read or the write channel, which can be different. If the read and the write channel are different, <b>SSL_get_fd()</b> will return the file descriptor of the read channel.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>-1</dt> 
<dd>The operation failed, because the underlying BIO is not of the correct type (suitable for file descriptors).</dd> 
<dt>&gt;=0</dt> 
<dd>The file descriptor linked to <b>ssl</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>SSL_set_fd</b>(3), <b>ssl</b>(7) , <b>bio</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
