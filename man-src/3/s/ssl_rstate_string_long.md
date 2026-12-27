---
title: "SSL_rstate_string_long(3)"
name: "ssl_rstate_string_long"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_rstate_string_long/"
description: "SSL_rstate_string, SSL_rstate_string_long – get textual description of state of an SSL object during read operation"
---

<p>SSL_rstate_string, SSL_rstate_string_long – get textual description of state of an SSL object during read operation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_rstate_string(SSL *ssl);
 const char *SSL_rstate_string_long(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_rstate_string()</b> returns a 2 letter string indicating the current read state of the SSL object <b>ssl</b>.</p>
<p><b>SSL_rstate_string_long()</b> returns a string indicating the current read state of the SSL object <b>ssl</b>.</p> <h2>NOTES</h2>
<p>When performing a read operation, the SSL/TLS engine must parse the record, consisting of header and body. When working in a blocking environment, SSL_rstate_string[_long]() should always return &quot;RD&quot;/&quot;read done&quot;.</p>
<p>This function should only seldom be needed in applications.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_rstate_string()</b> and <b>SSL_rstate_string_long()</b> can return the following values:</p>
<dl> 
<dt>&quot;RH&quot;/&quot;read header&quot;</dt> 
<dd>The header of the record is being evaluated.</dd> 
<dt>&quot;RB&quot;/&quot;read body&quot;</dt> 
<dd>The body of the record is being evaluated.</dd> 
<dt>&quot;unknown&quot;/&quot;unknown&quot;</dt> 
<dd>The read state is unknown. This should never happen.</dd>
</dl>
<p>When used with QUIC SSL objects, these functions always return &quot;RH&quot;/&quot;read header&quot; in normal conditions.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
