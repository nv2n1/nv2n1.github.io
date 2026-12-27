---
title: "SSL_up_ref(3)"
name: "ssl_up_ref"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_up_ref/"
description: "SSL_dup, SSL_new, SSL_up_ref – create an SSL structure for a connection"
---

<p>SSL_dup, SSL_new, SSL_up_ref – create an SSL structure for a connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL *SSL_dup(SSL *s);
 SSL *SSL_new(SSL_CTX *ctx);
 int SSL_up_ref(SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_new()</b> creates a new <b>SSL</b> structure which is needed to hold the data for a TLS/SSL connection. The new structure inherits the settings of the underlying context <b>ctx</b>: connection method, options, verification settings, timeout settings. An <b>SSL</b> structure is reference counted. Creating an <b>SSL</b> structure for the first time increments the reference count. Freeing it (using SSL_free) decrements it. When the reference count drops to zero, any memory or resources allocated to the <b>SSL</b> structure are freed.</p>
<p><b>SSL_up_ref()</b> increments the reference count for an existing <b>SSL</b> structure.</p>
<p>The function <b>SSL_dup()</b> creates and returns a new <b>SSL</b> structure from the same <b>SSL_CTX</b> that was used to create <i>s</i>. It additionally duplicates a subset of the settings in <i>s</i> into the new <b>SSL</b> object.</p>
<p>For <b>SSL_dup()</b> to work, the connection MUST be in its initial state and MUST NOT have yet started the SSL handshake. For connections that are not in their initial state <b>SSL_dup()</b> just increments an internal reference count and returns the <i>same</i> handle. It may be possible to use <b>SSL_clear</b>(3) to recycle an SSL handle that is not in its initial state for reuse, but this is best avoided. Instead, save and restore the session, if desired, and construct a fresh handle for each connection.</p>
<p>The subset of settings in <i>s</i> that are duplicated are:</p>
<dl> 
<dt>any session data if configured (including the session_id_context)</dt> 
 
<dt>any tmp_dh settings set via <b>SSL_set_tmp_dh</b>(3), <b>SSL_set_tmp_dh_callback</b>(3), or <b>SSL_set_dh_auto</b>(3)</dt> 
 
<dt>any configured certificates, private keys or certificate chains</dt> 
 
<dt>any configured signature algorithms, or client signature algorithms</dt> 
 
<dt>any DANE settings</dt> 
 
<dt>any Options set via <b>SSL_set_options</b>(3)</dt> 
 
<dt>any Mode set via <b>SSL_set_mode</b>(3)</dt> 
 
<dt>any minimum or maximum protocol settings set via <b>SSL_set_min_proto_version</b>(3) or <b>SSL_set_max_proto_version</b>(3) (Note: Only from OpenSSL 1.1.1h and above)</dt> 
 
<dt>any verify mode, callback or depth set via <b>SSL_set_verify</b>(3) or <b>SSL_set_verify_depth</b>(3) or any configured X509 verification parameters</dt> 
 
<dt>any msg callback or info callback set via <b>SSL_set_msg_callback</b>(3) or <b>SSL_set_info_callback</b>(3)</dt> 
 
<dt>any default password callback set via <b>SSL_set_default_passwd_cb</b>(3)</dt> 
 
<dt>any session id generation callback set via <b>SSL_set_generate_session_id</b>(3)</dt> 
 
<dt>any configured Cipher List</dt> 
 
<dt>initial accept (server) or connect (client) state</dt> 
 
<dt>the max cert list value set via <b>SSL_set_max_cert_list</b>(3)</dt> 
 
<dt>the read_ahead value set via <b>SSL_set_read_ahead</b>(3)</dt> 
 
<dt>application specific data set via <b>SSL_set_ex_data</b>(3)</dt> 
 
<dt>any CA list or client CA list set via <b>SSL_set0_CA_list</b>(3), <b>SSL_set0_client_CA_list()</b> or similar functions</dt> 
 
<dt>any security level settings or callbacks</dt> 
 
<dt>any configured serverinfo data</dt> 
 
<dt>any configured PSK identity hint</dt> 
 
<dt>any configured custom extensions</dt> 
 
<dt>any client certificate types configured via SSL_set1_client_certificate_types</dt> 
 
<dt>any Encrypted Client Hello (ECH) settings (see <b>SSL_set1_echstore</b>(3)).</dt> 
 
<dt>type of server certificate set via <b>SSL_set1_server_cert_type</b>(3).</dt> 
 
<dt>type of client certificate set via <b>SSL_set1_client_cert_type</b>(3).</dt> 
 
<dt>certificate transparency validation callback set via <b>SSL_set_ct_validation_callback</b>(3),</dt> 
 
<dt>OCSP validation set via <b>SSL_set_tlsext_status_type</b>(3).</dt> 

</dl>
<p><b>SSL_dup()</b> is not supported on QUIC SSL objects and returns NULL if called on such an object.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>NULL</dt> 
<dd>The creation of a new SSL structure failed. Check the error stack to find out the reason.</dd> 
<dt>Pointer to an SSL structure</dt> 
<dd>The return value points to an allocated SSL structure. <p><b>SSL_up_ref()</b> returns 1 for success and 0 for failure.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>SSL_free</b>(3), <b>SSL_clear</b>(3), <b>SSL_CTX_set_options</b>(3), <b>SSL_get_SSL_CTX</b>(3), <b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
