---
title: "SSLv23_client_method(3)"
name: "sslv23_client_method"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sslv23_client_method/"
description: "SSL_CTX_new, SSL_CTX_new_ex, SSL_CTX_up_ref, TLS_method, TLS_server_method, TLS_client_method, SSLv23_method, SSLv23_server_method, SSLv23_client_method, DTLS_method, DTLS_server_method, DTLS_client_method – create a new SSL_CTX object as framework for TLS/SSL or DTLS enabled functions"
---

<p>SSL_CTX_new, SSL_CTX_new_ex, SSL_CTX_up_ref, TLS_method, TLS_server_method, TLS_client_method, SSLv23_method, SSLv23_server_method, SSLv23_client_method, DTLS_method, DTLS_server_method, DTLS_client_method - create a new SSL_CTX object as framework for TLS/SSL or DTLS enabled functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL_CTX *SSL_CTX_new_ex(OSSL_LIB_CTX *libctx, const char *propq,
                         const SSL_METHOD *method);
 SSL_CTX *SSL_CTX_new(const SSL_METHOD *method);
 int SSL_CTX_up_ref(SSL_CTX *ctx);
 const SSL_METHOD *TLS_method(void);
 const SSL_METHOD *TLS_server_method(void);
 const SSL_METHOD *TLS_client_method(void);
 const SSL_METHOD *SSLv23_method(void);
 const SSL_METHOD *SSLv23_server_method(void);
 const SSL_METHOD *SSLv23_client_method(void);
 const SSL_METHOD *DTLS_method(void);
 const SSL_METHOD *DTLS_server_method(void);
 const SSL_METHOD *DTLS_client_method(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_new_ex()</b> creates a new <b>SSL_CTX</b> object, which holds various configuration and data relevant to SSL/TLS or DTLS session establishment. These are later inherited by the <b>SSL</b> object representing an active session. The <i>method</i> parameter specifies whether the context will be used for the client or server side or both - for details see the &quot;NOTES&quot; below. The library context <i>libctx</i> (see <b>OSSL_LIB_CTX</b>(3)) is used to provide the cryptographic algorithms needed for the session. Any cryptographic algorithms that are used by any <b>SSL</b> objects created from this <b>SSL_CTX</b> will be fetched from the <i>libctx</i> using the property query string <i>propq</i> (see &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7). Either or both the <i>libctx</i> or <i>propq</i> parameters may be NULL.</p>
<p><b>SSL_CTX_new()</b> does the same as <b>SSL_CTX_new_ex()</b> except that the default library context is used and no property query string is specified.</p>
<p>An <b>SSL_CTX</b> object is reference counted. Creating an <b>SSL_CTX</b> object for the first time increments the reference count. Freeing the <b>SSL_CTX</b> (using SSL_CTX_free) decrements it. When the reference count drops to zero, any memory or resources allocated to the <b>SSL_CTX</b> object are freed. <b>SSL_CTX_up_ref()</b> increments the reference count for an existing <b>SSL_CTX</b> structure.</p>
<p>An <b>SSL_CTX</b> object should not be changed after it is used to create any <b>SSL</b> objects or from multiple threads concurrently, since the implementation does not provide serialization of access for these cases.</p> <h2>NOTES</h2>
<p>On session establishment, by default, no peer credentials verification is done. This must be explicitly requested, typically using <b>SSL_CTX_set_verify</b>(3). For verifying peer certificates many options can be set using various functions such as <b>SSL_CTX_load_verify_locations</b>(3) and <b>SSL_CTX_set1_param</b>(3).</p>
<p>The SSL/(D)TLS implementation uses the <b>X509_STORE_CTX_set_default</b>(3) function to prepare checks for <b>X509_PURPOSE_SSL_SERVER</b> on the client side and <b>X509_PURPOSE_SSL_CLIENT</b> on the server side. The <b>X509_VERIFY_PARAM_set_purpose</b>(3) function can be used, also in conjunction with <b>SSL_CTX_get0_param</b>(3), to override the default purpose of the session.</p>
<p>The SSL_CTX object uses <i>method</i> as the connection method. Three method variants are available: a generic method (for either client or server use), a server-only method, and a client-only method.</p>
<p>The <i>method</i> parameter of <b>SSL_CTX_new_ex()</b> and <b>SSL_CTX_new()</b> can be one of the following:</p>
<dl> 
<dt><b>SSLv23_method()</b>, <b>SSLv23_server_method()</b>, <b>SSLv23_client_method()</b></dt> 
<dd>These functions do not exist anymore, they have been renamed to <b>TLS_method()</b>, <b>TLS_server_method()</b> and <b>TLS_client_method()</b> respectively. Currently, the old function calls are renamed to the corresponding new ones by preprocessor macros, to ensure that existing code which uses the old function names still compiles. However, using the old function names is deprecated and new code should call the new functions instead.</dd> 
<dt><b>TLS_method()</b>, <b>TLS_server_method()</b>, <b>TLS_client_method()</b></dt> 
<dd>These are the general-purpose <i>version-flexible</i> SSL/TLS methods. The actual protocol version used will be negotiated to the highest version mutually supported by the client and the server. The supported protocols are TLSv1, TLSv1.1, TLSv1.2 and TLSv1.3.</dd> 
<dt><b>DTLS_method()</b>, <b>DTLS_server_method()</b>, <b>DTLS_client_method()</b></dt> 
<dd>These are the version-flexible DTLS methods. The supported protocols are DTLS 1.0 and DTLS 1.2.</dd>
</dl>
<p><b>SSL_CTX_new()</b> initializes the list of ciphers, the session cache setting, the callbacks, the keys and certificates and the options to their default values.</p>
<p><b>TLS_method()</b>, <b>TLS_server_method()</b>, <b>TLS_client_method()</b>, <b>DTLS_method()</b>, <b>DTLS_server_method()</b> and <b>DTLS_client_method()</b> are the <i>version-flexible</i> methods.</p>
<p>If you want to limit the supported protocols for the version flexible methods you can use <b>SSL_CTX_set_min_proto_version</b>(3), <b>SSL_set_min_proto_version</b>(3), <b>SSL_CTX_set_max_proto_version</b>(3) and <b>SSL_set_max_proto_version</b>(3) functions. Using these functions it is possible to choose e.g. <b>TLS_server_method()</b> and be able to negotiate with all possible clients, but to only allow newer protocols like TLS 1.0, TLS 1.1, TLS 1.2 or TLS 1.3.</p>
<p>The list of protocols available can also be limited using the <b>SSL_OP_NO_SSLv3</b>, <b>SSL_OP_NO_TLSv1</b>, <b>SSL_OP_NO_TLSv1_1</b>, <b>SSL_OP_NO_TLSv1_3</b>, <b>SSL_OP_NO_TLSv1_2</b> and <b>SSL_OP_NO_TLSv1_3</b> options of the <b>SSL_CTX_set_options</b>(3) or <b>SSL_set_options</b>(3) functions, but this approach is not recommended. Clients should avoid creating &quot;holes&quot; in the set of protocols they support. When disabling a protocol, make sure that you also disable either all previous or all subsequent protocol versions. In clients, when a protocol version is disabled without disabling <i>all</i> previous protocol versions, the effect is to also disable all subsequent protocol versions.</p>
<p>The SSLv3 protocol is deprecated and should generally not be used. Applications should typically use <b>SSL_CTX_set_min_proto_version</b>(3) to set the minimum protocol to at least <b>TLS1_VERSION</b>.</p> <h2>RETURN VALUES</h2>
<p>The following return values can occur:</p>
<dl> 
<dt>NULL</dt> 
<dd>The creation of a new SSL_CTX object failed. Check the error stack to find out the reason.</dd> 
<dt>Pointer to an SSL_CTX object</dt> 
<dd>The return value points to an allocated SSL_CTX object. <p><b>SSL_CTX_up_ref()</b> returns 1 for success and 0 for failure.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>SSL_CTX_set_options</b>(3), <b>SSL_CTX_free</b>(3), <b>X509_STORE_CTX_set_default</b>(3), <b>SSL_CTX_set_verify</b>(3), <b>SSL_CTX_set1_param</b>(3), <b>SSL_CTX_get0_param</b>(3), <b>SSL_connect</b>(3), <b>SSL_accept</b>(3), <b>SSL_CTX_set_min_proto_version</b>(3), <b>ssl</b>(7), <b>SSL_set_connect_state</b>(3)</p> <h2>HISTORY</h2>
<p>Support for SSLv2 and the corresponding <b>SSLv2_method()</b>, <b>SSLv2_server_method()</b> and <b>SSLv2_client_method()</b> functions where removed in OpenSSL 1.1.0.</p>
<p><b>SSLv23_method()</b>, <b>SSLv23_server_method()</b> and <b>SSLv23_client_method()</b> were deprecated and the preferred <b>TLS_method()</b>, <b>TLS_server_method()</b> and <b>TLS_client_method()</b> functions were added in OpenSSL 1.1.0.</p>
<p>All version-specific methods were deprecated in OpenSSL 1.1.0.</p>
<p><b>SSL_CTX_new_ex()</b> was added in OpenSSL 3.0.</p>
<p>All version-specific methods were removed in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
