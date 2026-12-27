---
title: "SSL_CONF_CTX_set1_prefix(3)"
name: "ssl_conf_ctx_set1_prefix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_conf_ctx_set1_prefix/"
description: "SSL_CONF_CTX_set1_prefix – Set configuration context command prefix"
---

<p>SSL_CONF_CTX_set1_prefix – Set configuration context command prefix</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 unsigned int SSL_CONF_CTX_set1_prefix(SSL_CONF_CTX *cctx, const char *prefix);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>SSL_CONF_CTX_set1_prefix()</b> sets the command prefix of <b>cctx</b> to <b>prefix</b>. If <b>prefix</b> is <b>NULL</b> it is restored to the default value.</p> <h2>NOTES</h2>
<p>Command prefixes alter the commands recognised by subsequent <b>SSL_CONF_cmd()</b> calls. For example for files, if the prefix &quot;SSL&quot; is set then command names such as &quot;SSLProtocol&quot;, &quot;SSLOptions&quot; etc. are recognised instead of &quot;Protocol&quot; and &quot;Options&quot;. Similarly for command lines if the prefix is &quot;--ssl-&quot; then &quot;--ssl-no_tls1_2&quot; is recognised instead of &quot;-no_tls1_2&quot;.</p>
<p>If the <b>SSL_CONF_FLAG_CMDLINE</b> flag is set then prefix checks are case sensitive and &quot;-&quot; is the default. In the unlikely even an application explicitly wants to set no prefix it must be explicitly set to &quot;&quot;.</p>
<p>If the <b>SSL_CONF_FLAG_FILE</b> flag is set then prefix checks are case insensitive and no prefix is the default.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CONF_CTX_set1_prefix()</b> returns 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CONF_CTX_new</b>(3), <b>SSL_CONF_CTX_set_flags</b>(3), <b>SSL_CONF_CTX_set_ssl_ctx</b>(3), <b>SSL_CONF_cmd</b>(3), <b>SSL_CONF_cmd_argv</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
