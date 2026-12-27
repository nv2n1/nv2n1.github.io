---
title: "SSL_CTX_set_default_ctlog_list_file(3)"
name: "ssl_ctx_set_default_ctlog_list_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_default_ctlog_list_file/"
description: "SSL_CTX_set_default_ctlog_list_file, SSL_CTX_set_ctlog_list_file – load a Certificate Transparency log list from a file"
---

<p>SSL_CTX_set_default_ctlog_list_file, SSL_CTX_set_ctlog_list_file – load a Certificate Transparency log list from a file</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_CTX_set_default_ctlog_list_file(SSL_CTX *ctx);
 int SSL_CTX_set_ctlog_list_file(SSL_CTX *ctx, const char *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_default_ctlog_list_file()</b> loads a list of Certificate Transparency (CT) logs from the default file location, &quot;ct_log_list.cnf&quot;, found in the directory where OpenSSL is installed.</p>
<p><b>SSL_CTX_set_ctlog_list_file()</b> loads a list of CT logs from a specific path. See <b>CTLOG_STORE_new</b>(3) for the file format.</p> <h2>NOTES</h2>
<p>These functions will not clear the existing CT log list - it will be appended to. To replace the existing list, use <b>SSL_CTX_set0_ctlog_store</b>(3) first.</p>
<p>If an error occurs whilst parsing a particular log entry in the file, that log entry will be skipped.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_default_ctlog_list_file()</b> and <b>SSL_CTX_set_ctlog_list_file()</b> return 1 if the log list is successfully loaded, and 0 if an error occurs. In the case of an error, the log list may have been partially loaded.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_ct_validation_callback</b>(3), <b>CTLOG_STORE_new</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
