---
title: "SSL_want_client_hello_cb(3)"
name: "ssl_want_client_hello_cb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_want_client_hello_cb/"
description: "SSL_want, SSL_want_nothing, SSL_want_read, SSL_want_write, SSL_want_x509_lookup, SSL_want_retry_verify, SSL_want_async, SSL_want_async_job, SSL_want_client_hello_cb – obtain state information TLS/SSL I/O operation"
---

<p>SSL_want, SSL_want_nothing, SSL_want_read, SSL_want_write, SSL_want_x509_lookup, SSL_want_retry_verify, SSL_want_async, SSL_want_async_job, SSL_want_client_hello_cb – obtain state information TLS/SSL I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_want(const SSL *ssl);
 int SSL_want_nothing(const SSL *ssl);
 int SSL_want_read(const SSL *ssl);
 int SSL_want_write(const SSL *ssl);
 int SSL_want_x509_lookup(const SSL *ssl);
 int SSL_want_retry_verify(const SSL *ssl);
 int SSL_want_async(const SSL *ssl);
 int SSL_want_async_job(const SSL *ssl);
 int SSL_want_client_hello_cb(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_want()</b> returns state information for the SSL object <b>ssl</b>. <b>ssl</b> <b>MUST NOT</b> be NULL.</p>
<p>The other SSL_want_*() calls are shortcuts for the possible states returned by <b>SSL_want()</b>.</p> <h2>NOTES</h2>
<p><b>SSL_want()</b> examines the internal state information of the SSL object. Its return values are similar to that of <b>SSL_get_error</b>(3). Unlike <b>SSL_get_error</b>(3), which also evaluates (indirectly) the error queue, the results are obtained by examining an internal state flag only. The information must therefore only be used for normal operation under nonblocking I/O. Error conditions are not handled and must be treated using <b>SSL_get_error</b>(3).</p>
<p>The result returned by <b>SSL_want()</b> should always be consistent with the result of <b>SSL_get_error</b>(3).</p> <h2>RETURN VALUES</h2>
<p>The following return values can currently occur for <b>SSL_want()</b>:</p>
<dl> 
<dt>SSL_NOTHING</dt> 
<dd>There is no data to be written or to be read.</dd> 
<dt>SSL_WRITING</dt> 
<dd>There are data in the SSL buffer that must be written to the underlying <b>BIO</b> layer in order to complete the actual SSL_*() operation. A call to <b>SSL_get_error</b>(3) should return <b>SSL_ERROR_WANT_WRITE</b>.</dd> 
<dt>SSL_READING</dt> 
<dd>More data must be read from the underlying <b>BIO</b> layer in order to complete the actual SSL_*() operation. A call to <b>SSL_get_error</b>(3) should return <b>SSL_ERROR_WANT_READ</b>.</dd> 
<dt>SSL_X509_LOOKUP</dt> 
<dd>The operation did not complete because an application callback set by <b>SSL_CTX_set_client_cert_cb()</b> has asked to be called again. A call to <b>SSL_get_error</b>(3) should return <b>SSL_ERROR_WANT_X509_LOOKUP</b>.</dd> 
<dt>SSL_RETRY_VERIFY</dt> 
<dd>The operation did not complete because a certificate verification callback has asked to be called again via <b>SSL_set_retry_verify</b>(3). A call to <b>SSL_get_error</b>(3) should return <b>SSL_ERROR_WANT_RETRY_VERIFY</b>.</dd> 
<dt>SSL_ASYNC_PAUSED</dt> 
<dd>An asynchronous operation partially completed and was then paused. See <b>SSL_get_all_async_fds</b>(3). A call to <b>SSL_get_error</b>(3) should return <b>SSL_ERROR_WANT_ASYNC</b>.</dd> 
<dt>SSL_ASYNC_NO_JOBS</dt> 
<dd>The asynchronous job could not be started because there were no async jobs available in the pool (see <b>ASYNC_init_thread</b>(3)). A call to <b>SSL_get_error</b>(3) should return <b>SSL_ERROR_WANT_ASYNC_JOB</b>.</dd> 
<dt>SSL_CLIENT_HELLO_CB</dt> 
<dd>The operation did not complete because an application callback set by <b>SSL_CTX_set_client_hello_cb()</b> has asked to be called again. A call to <b>SSL_get_error</b>(3) should return <b>SSL_ERROR_WANT_CLIENT_HELLO_CB</b>.</dd>
</dl>
<p><b>SSL_want_nothing()</b>, <b>SSL_want_read()</b>, <b>SSL_want_write()</b>, <b>SSL_want_x509_lookup()</b>, <b>SSL_want_retry_verify()</b>, <b>SSL_want_async()</b>, <b>SSL_want_async_job()</b>, and <b>SSL_want_client_hello_cb()</b> return 1 when the corresponding condition is true or 0 otherwise.</p> <h2>QUIC-SPECIFIC CONSIDERATIONS</h2>
<p>For QUIC, these functions relate only to the TLS handshake layer.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_error</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_want_client_hello_cb()</b> function and the SSL_CLIENT_HELLO_CB return value were added in OpenSSL 1.1.1.</p>
<p><b>SSL_want_retry_verify()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
