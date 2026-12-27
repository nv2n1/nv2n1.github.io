---
title: "SSL_group_to_name(3)"
name: "ssl_group_to_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_group_to_name/"
description: "SSL_group_to_name – get name of group"
---

<p>SSL_group_to_name – get name of group</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_group_to_name(SSL *ssl, int id);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_group_to_name()</b> is used to retrieve the TLS group name associated with a given TLS group ID, as registered via built-in or external providers and as returned by a call to <b>SSL_get1_groups()</b> or <b>SSL_get_shared_group()</b>.</p> <h2>RETURN VALUES</h2>
<p>If non-NULL, <b>SSL_group_to_name()</b> returns the TLS group name corresponding to the given <i>id</i> as a NUL-terminated string. If <b>SSL_group_to_name()</b> returns NULL, an error occurred; possibly no corresponding tlsname was registered during provider initialisation.</p>
<p>Note that the return value is valid only during the lifetime of the SSL object <i>ssl</i>.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
