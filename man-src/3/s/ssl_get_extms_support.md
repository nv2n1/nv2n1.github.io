---
title: "SSL_get_extms_support(3)"
name: "ssl_get_extms_support"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_extms_support/"
description: "SSL_get_extms_support – extended master secret support"
---

<p>SSL_get_extms_support – extended master secret support</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_get_extms_support(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_extms_support()</b> indicates whether the current session used extended master secret.</p>
<p>This function is implemented as a macro.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_get_extms_support()</b> returns 1 if the current session used extended master secret, 0 if it did not and -1 if a handshake is currently in progress i.e. it is not possible to determine if extended master secret was used.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
