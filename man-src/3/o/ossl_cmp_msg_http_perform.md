---
title: "OSSL_CMP_MSG_http_perform(3)"
name: "ossl_cmp_msg_http_perform"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_msg_http_perform/"
description: "OSSL_CMP_MSG_http_perform – client-side HTTP(S) transfer of a CMP request-response pair"
---

<p>OSSL_CMP_MSG_http_perform – client-side HTTP(S) transfer of a CMP request-response pair</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cmp.h&gt;
 OSSL_CMP_MSG *OSSL_CMP_MSG_http_perform(OSSL_CMP_CTX *ctx,
                                         const OSSL_CMP_MSG *req);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_CMP_MSG_http_perform()</b> sends the given PKIMessage <i>req</i> to the CMP server specified in <i>ctx</i> and returns the result obtained from it.</p>
<p>If <b>OSSL_CMP_CTX_set_transfer_cb_arg</b>(3) has been used to set the transfer callback argument then the provided pointer <i>bios</i> is taken as a two-element <b>BIO</b> array to use for the exchange with the server as described for the <i>bio</i> and <i>rbio</i> parameters of <b>OSSL_HTTP_open</b>(3). For instance, the two BIO pointers may be equal and refer to a TLS connection, such as in BRSKI-AE where a pre-established TLS channel is reused for CMP.</p>
<p>Otherwise the server specified via <b>OSSL_CMP_CTX_set1_server</b>(3) and optionally <b>OSSL_CMP_CTX_set_serverPort</b>(3) is contacted, where the default port is 80 for HTTP and 443 for HTTPS. The HTTP path (aka &quot;CMP alias&quot; in this context) to use is by default &quot;/&quot;, otherwise the string specified via <b>OSSL_CMP_CTX_set1_serverPath</b>(3). On success the function returns the server's response PKIMessage.</p>
<p>The function makes use of any HTTP callback function set via <b>OSSL_CMP_CTX_set_http_cb</b>(3). It respects any timeout value set via <b>OSSL_CMP_CTX_set_option</b>(3) with an <b>OSSL_CMP_OPT_MSG_TIMEOUT</b> argument. It also respects any HTTP(S) proxy options set via <b>OSSL_CMP_CTX_set1_proxy</b>(3) and <b>OSSL_CMP_CTX_set1_no_proxy</b>(3) and the respective environment variables. Proxying plain HTTP is supported directly, while using a proxy for HTTPS connections requires a suitable callback function such as <b>OSSL_HTTP_proxy_connect</b>(3).</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810. HTTP transfer for CMP is defined in RFC 9811.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CMP_MSG_http_perform()</b> returns the received CMP response message on success, else NULL.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_CMP_CTX_new</b>(3), <b>OSSL_HTTP_open</b>(3), and <b>OSSL_HTTP_proxy_connect</b>(3).</p> <h2>HISTORY</h2>
<p>The OpenSSL CMP support was added in OpenSSL 3.0.</p>
<p>The <b>OSSL_CMP_MSG_http_perform()</b> use of transfer_cb_arg was added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
