---
title: "SSL_CONF_CTX_clear_flags(3)"
name: "ssl_conf_ctx_clear_flags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_conf_ctx_clear_flags/"
description: "SSL_CONF_CTX_set_flags, SSL_CONF_CTX_clear_flags – Set or clear SSL configuration context flags"
---

<p>SSL_CONF_CTX_set_flags, SSL_CONF_CTX_clear_flags – Set or clear SSL configuration context flags</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 unsigned int SSL_CONF_CTX_set_flags(SSL_CONF_CTX *cctx, unsigned int flags);
 unsigned int SSL_CONF_CTX_clear_flags(SSL_CONF_CTX *cctx, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>SSL_CONF_CTX_set_flags()</b> sets <b>flags</b> in the context <b>cctx</b>.</p>
<p>The function <b>SSL_CONF_CTX_clear_flags()</b> clears <b>flags</b> in the context <b>cctx</b>.</p> <h2>NOTES</h2>
<p>The flags set affect how subsequent calls to <b>SSL_CONF_cmd()</b> or <b>SSL_CONF_argv()</b> behave.</p>
<p>Currently the following <b>flags</b> values are recognised:</p>
<dl> 
<dt>SSL_CONF_FLAG_CMDLINE, SSL_CONF_FLAG_FILE</dt> 
<dd>recognise options intended for command line or configuration file use. One of these flags, but not both, must be set. If an attempt is made to set one of these flags when the other is already set then the new flag is ignored.</dd> 
<dt>SSL_CONF_FLAG_CLIENT, SSL_CONF_FLAG_SERVER</dt> 
<dd>recognise options intended for use in SSL/TLS clients or servers. One or both of these flags must be set.</dd> 
<dt>SSL_CONF_FLAG_CERTIFICATE</dt> 
<dd>recognise certificate and private key options.</dd> 
<dt>SSL_CONF_FLAG_REQUIRE_PRIVATE</dt> 
<dd>If this option is set then if a private key is not specified for a certificate it will attempt to load a private key from the certificate file when <b>SSL_CONF_CTX_finish()</b> is called. If a key cannot be loaded from the certificate file an error occurs.</dd> 
<dt>SSL_CONF_FLAG_SHOW_ERRORS</dt> 
<dd>indicate errors relating to unrecognised options or missing arguments in the error queue. If this option isn't set such errors are only reflected in the return values of <b>SSL_CONF_set_cmd()</b> or <b>SSL_CONF_set_argv()</b></dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>SSL_CONF_CTX_set_flags()</b> and <b>SSL_CONF_CTX_clear_flags()</b> returns the new flags value after setting or clearing flags.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CONF_CTX_new</b>(3), <b>SSL_CONF_CTX_set_ssl_ctx</b>(3), <b>SSL_CONF_CTX_set1_prefix</b>(3), <b>SSL_CONF_cmd</b>(3), <b>SSL_CONF_cmd_argv</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
