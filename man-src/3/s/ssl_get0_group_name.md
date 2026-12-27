---
title: "SSL_get0_group_name(3)"
name: "ssl_get0_group_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get0_group_name/"
description: "SSL_get0_group_name – get name of the group that was used for the key agreement of the current TLS session establishment"
---

<p>SSL_get0_group_name – get name of the group that was used for the key agreement of the current TLS session establishment</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_get0_group_name(SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get0_group_name()</b> returns the name of the group that was used for the key agreement of the current TLS session establishment.</p> <h2>RETURN VALUES</h2>
<p>If non-NULL, <b>SSL_get0_group_name()</b> returns the name of the group that was used for the key agreement of the current TLS session establishment. If <b>SSL_get0_group_name()</b> returns NULL, an error occurred; possibly no TLS session has been established. See also <b>SSL_get_negotiated_group</b>(3).</p>
<p>Note that the return value is valid only during the lifetime of the SSL object <i>ssl</i>.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_negotiated_group</b>(3)</p> <h2>HISTORY</h2>
<p>This function was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
