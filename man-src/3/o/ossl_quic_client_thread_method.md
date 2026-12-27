---
title: "OSSL_QUIC_client_thread_method(3)"
name: "ossl_quic_client_thread_method"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_quic_client_thread_method/"
description: "OSSL_QUIC_client_method, OSSL_QUIC_client_thread_method, OSSL_QUIC_server_method, OSSL_QUIC_method – Provide SSL_METHOD objects for QUIC enabled functions"
---

<p>OSSL_QUIC_client_method, OSSL_QUIC_client_thread_method, OSSL_QUIC_server_method, OSSL_QUIC_method – Provide SSL_METHOD objects for QUIC enabled functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/quic.h&gt;
 const SSL_METHOD *OSSL_QUIC_client_method(void);
 const SSL_METHOD *OSSL_QUIC_client_thread_method(void);
 const SSL_METHOD *OSSL_QUIC_server_method(void);
 const SSL_METHOD *OSSL_QUIC_method(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>OSSL_QUIC_client_method()</b>, <b>OSSL_QUIC_client_thread_method()</b>, and <b>OSSL_QUIC_server_method()</b> functions provide methods for the <b>SSL_CTX_new_ex</b>(3) function to provide QUIC protocol support.</p>
<p>The <b>OSSL_QUIC_client_thread_method()</b> uses threads to allow for a blocking mode of operation and avoid the need to return control to the OpenSSL library for processing time based events. The <b>OSSL_QUIC_client_method()</b> does not use threads and depends on nonblocking mode of operation and the application periodically calling SSL functions.</p>
<p>The <b>OSSL_QUIC_server_method()</b> provides server-side QUIC protocol support and must be used with the <b>SSL_new_listener</b>(3) API. Attempting to use <b>OSSL_QUIC_server_method()</b> with <b>SSL_new</b>(3) will result in an error.</p>
<p>The <b>OSSL_QUIC_method()</b> provides generic QUIC protocol support when a user wishes to defer selection of server or client protocol functionality until such time as a connection is made. This is similar to the functionality provided by <b>DTLS_method</b>(3), and can be used with the <b>SSL_listen_ex()</b> call, which behaves similarly to <b>DTLSv1_listen</b>(3).</p> <h2>RETURN VALUES</h2>
<p>These functions return pointers to the constant method objects.</p> <h2>SEE ALSO</h2>
<p><b>SSL_CTX_new_ex</b>(3), <b>SSL_new_listener</b>(3), <b>SSL_listen_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_QUIC_client_method()</b> and <b>OSSL_QUIC_client_thread_method()</b> were added in OpenSSL 3.2.</p>
<p><b>OSSL_QUIC_server_method()</b> was added in OpenSSL 3.5.</p>
<p><b>OSSL_QUIC_method()</b> was added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
