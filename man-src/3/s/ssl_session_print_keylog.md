---
title: "SSL_SESSION_print_keylog(3)"
name: "ssl_session_print_keylog"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_print_keylog/"
description: "SSL_SESSION_print, SSL_SESSION_print_fp, SSL_SESSION_print_keylog – printf information about a session"
---

<p>SSL_SESSION_print, SSL_SESSION_print_fp, SSL_SESSION_print_keylog – printf information about a session</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_SESSION_print(BIO *fp, const SSL_SESSION *ses);
 int SSL_SESSION_print_fp(FILE *fp, const SSL_SESSION *ses);
 int SSL_SESSION_print_keylog(BIO *bp, const SSL_SESSION *x);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_print()</b> prints summary information about the session provided in <b>ses</b> to the BIO <b>fp</b>.</p>
<p><b>SSL_SESSION_print_fp()</b> does the same as <b>SSL_SESSION_print()</b> except it prints it to the FILE <b>fp</b>.</p>
<p><b>SSL_SESSION_print_keylog()</b> prints session information to the provided BIO &lt;bp&gt; in NSS keylog format.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_print()</b>, <b>SSL_SESSION_print_fp()</b> and SSL_SESSION_print_keylog return 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
