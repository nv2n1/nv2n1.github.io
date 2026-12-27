---
title: "SSL_state_string_long(3)"
name: "ssl_state_string_long"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_state_string_long/"
description: "SSL_state_string, SSL_state_string_long – get textual description of state of an SSL object"
---

<p>SSL_state_string, SSL_state_string_long – get textual description of state of an SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_state_string(const SSL *ssl);
 const char *SSL_state_string_long(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_state_string()</b> returns an abbreviated string indicating the current state of the SSL object <b>ssl</b>. The returned NUL-terminated string contains 6 or fewer characters.</p>
<p><b>SSL_state_string_long()</b> returns a descriptive string indicating the current state of the SSL object <b>ssl</b>.</p> <h2>NOTES</h2>
<p>During its use, an SSL objects passes several states. The state is internally maintained. Querying the state information is not very informative before or when a connection has been established. It however can be of significant interest during the handshake.</p>
<p>When using nonblocking sockets, the function call performing the handshake may return with SSL_ERROR_WANT_READ or SSL_ERROR_WANT_WRITE condition, so that SSL_state_string[_long]() may be called.</p>
<p>For both blocking or nonblocking sockets, the details state information can be used within the info_callback function set with the <b>SSL_set_info_callback()</b> call.</p> <h2>RETURN VALUES</h2>
<p>Detailed description of possible states to be included later.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_info_callback</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
