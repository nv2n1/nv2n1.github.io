---
title: "SSL_CONF_cmd_argv(3)"
name: "ssl_conf_cmd_argv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_conf_cmd_argv/"
description: "SSL_CONF_cmd_argv – SSL configuration command line processing"
---

<p>SSL_CONF_cmd_argv – SSL configuration command line processing</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CONF_cmd_argv(SSL_CONF_CTX *cctx, int *pargc, char ***pargv);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>SSL_CONF_cmd_argv()</b> processes at most two command line arguments from <b>pargv</b> and <b>pargc</b>. The values of <b>pargv</b> and <b>pargc</b> are updated to reflect the number of command options processed. The <b>pargc</b> argument can be set to <b>NULL</b> if it is not used.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CONF_cmd_argv()</b> returns the number of command arguments processed: 0, 1, 2 or a negative error code.</p>
<p>If -2 is returned then an argument for a command is missing.</p>
<p>If -1 is returned the command is recognised but couldn't be processed due to an error: for example a syntax error in the argument.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CONF_CTX_new</b>(3), <b>SSL_CONF_CTX_set_flags</b>(3), <b>SSL_CONF_CTX_set1_prefix</b>(3), <b>SSL_CONF_CTX_set_ssl_ctx</b>(3), <b>SSL_CONF_cmd</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
