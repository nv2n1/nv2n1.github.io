---
title: "SSL_get_verify_result(3)"
name: "ssl_get_verify_result"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_verify_result/"
description: "SSL_get_verify_result – get result of peer certificate verification"
---

<p>SSL_get_verify_result – get result of peer certificate verification</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_get_verify_result(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_verify_result()</b> returns the result of the verification of the X509 certificate presented by the peer, if any. <i>ssl</i> <b>MUST NOT</b> be NULL.</p> <h2>NOTES</h2>
<p><b>SSL_get_verify_result()</b> can only return one error code while the verification of a certificate can fail because of many reasons at the same time. Only the last verification error that occurred during the processing is available from <b>SSL_get_verify_result()</b>.</p>
<p>Sometimes there can be a sequence of errors leading to the verification failure as reported by <b>SSL_get_verify_result()</b>. To get the errors, it is necessary to setup a verify callback via <b>SSL_CTX_set_verify</b>(3) or <b>SSL_set_verify</b>(3) and retrieve the errors from the error stack there, because once <b>SSL_connect</b>(3) returns, these errors may no longer be available.</p>
<p>The verification result is part of the established session and is restored when a session is reused.</p> <h2>BUGS</h2>
<p>If no peer certificate was presented, the returned result code is X509_V_OK. This is because no verification error occurred, it does however not indicate success. <b>SSL_get_verify_result()</b> is only useful in connection with <b>SSL_get_peer_certificate</b>(3).</p> <h2>RETURN VALUES</h2>
<p>The following return values can currently occur:</p>
<dl> 
<dt>X509_V_OK</dt> 
<dd>The verification succeeded or no peer certificate was presented.</dd> 
<dt>Any other value</dt> 
<dd>Documented in <b>openssl-verify</b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_set_verify_result</b>(3), <b>SSL_get_peer_certificate</b>(3), <b>openssl-verify</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
