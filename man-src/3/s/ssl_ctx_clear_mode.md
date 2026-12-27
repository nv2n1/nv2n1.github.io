---
title: "SSL_CTX_clear_mode(3)"
name: "ssl_ctx_clear_mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_clear_mode/"
description: "SSL_CTX_set_mode, SSL_CTX_clear_mode, SSL_set_mode, SSL_clear_mode, SSL_CTX_get_mode, SSL_get_mode – manipulate SSL engine mode"
---

<p>SSL_CTX_set_mode, SSL_CTX_clear_mode, SSL_set_mode, SSL_clear_mode, SSL_CTX_get_mode, SSL_get_mode – manipulate SSL engine mode</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_CTX_set_mode(SSL_CTX *ctx, long mode);
 long SSL_CTX_clear_mode(SSL_CTX *ctx, long mode);
 long SSL_set_mode(SSL *ssl, long mode);
 long SSL_clear_mode(SSL *ssl, long mode);
 long SSL_CTX_get_mode(SSL_CTX *ctx);
 long SSL_get_mode(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_mode()</b> adds the mode set via bit-mask in <b>mode</b> to <b>ctx</b>. Options already set before are not cleared. <b>SSL_CTX_clear_mode()</b> removes the mode set via bit-mask in <b>mode</b> from <b>ctx</b>.</p>
<p><b>SSL_set_mode()</b> adds the mode set via bit-mask in <b>mode</b> to <b>ssl</b>. Options already set before are not cleared. <b>SSL_clear_mode()</b> removes the mode set via bit-mask in <b>mode</b> from <b>ssl</b>.</p>
<p><b>SSL_CTX_get_mode()</b> returns the mode set for <b>ctx</b>.</p>
<p><b>SSL_get_mode()</b> returns the mode set for <b>ssl</b>.</p> <h2>NOTES</h2>
<p>The following mode changes are available:</p>
<dl> 
<dt>SSL_MODE_ENABLE_PARTIAL_WRITE</dt> 
<dd>Allow SSL_write_ex(..., n, &amp;r) to return with 0 &lt; r &lt; n (i.e. report success when just a single record has been written). This works in a similar way for <b>SSL_write()</b>. When not set (the default), <b>SSL_write_ex()</b> or <b>SSL_write()</b> will only report success once the complete chunk was written. Once <b>SSL_write_ex()</b> or <b>SSL_write()</b> returns successful, <b>r</b> bytes have been written and the next call to <b>SSL_write_ex()</b> or <b>SSL_write()</b> must only send the n-r bytes left, imitating the behaviour of <b>write()</b>. <p>This mode cannot be enabled while in the middle of an incomplete write operation.</p> </dd> 
<dt>SSL_MODE_ACCEPT_MOVING_WRITE_BUFFER</dt> 
<dd>Make it possible to retry <b>SSL_write_ex()</b> or <b>SSL_write()</b> with changed buffer location (the buffer contents must stay the same). This is not the default to avoid the misconception that nonblocking <b>SSL_write()</b> behaves like nonblocking <b>write()</b>.</dd> 
<dt>SSL_MODE_AUTO_RETRY</dt> 
<dd>During normal operations, non-application data records might need to be sent or received that the application is not aware of. If a non-application data record was processed, <b>SSL_read_ex</b>(3) and <b>SSL_read</b>(3) can return with a failure and indicate the need to retry with <b>SSL_ERROR_WANT_READ</b>. If such a non-application data record was processed, the flag <b>SSL_MODE_AUTO_RETRY</b> causes it to try to process the next record instead of returning. <p>In a nonblocking environment applications must be prepared to handle incomplete read/write operations. Setting <b>SSL_MODE_AUTO_RETRY</b> for a nonblocking <b>BIO</b> will process non-application data records until either no more data is available or an application data record has been processed.</p> <p>In a blocking environment, applications are not always prepared to deal with the functions returning intermediate reports such as retry requests, and setting the <b>SSL_MODE_AUTO_RETRY</b> flag will cause the functions to only return after successfully processing an application data record or a failure.</p> <p>Turning off <b>SSL_MODE_AUTO_RETRY</b> can be useful with blocking <b>BIO</b>s in case they are used in combination with something like <b>select()</b> or <b>poll()</b>. Otherwise the call to <b>SSL_read()</b> or <b>SSL_read_ex()</b> might hang when a non-application record was sent and no application data was sent.</p> </dd> 
<dt>SSL_MODE_RELEASE_BUFFERS</dt> 
<dd>When we no longer need a read buffer or a write buffer for a given SSL, then release the memory we were using to hold it. Using this flag can save around 34k per idle SSL connection. This flag has no effect on SSL v2 connections, or on DTLS connections.</dd> 
<dt>SSL_MODE_SEND_FALLBACK_SCSV</dt> 
<dd>Send TLS_FALLBACK_SCSV in the ClientHello. To be set only by applications that reconnect with a downgraded protocol version; see draft-ietf-tls-downgrade-scsv-00 for details. <p>DO NOT ENABLE THIS if your application attempts a normal handshake. Only use this in explicit fallback retries, following the guidance in draft-ietf-tls-downgrade-scsv-00.</p> </dd> 
<dt>SSL_MODE_ASYNC</dt> 
<dd>Enable asynchronous processing. TLS I/O operations may indicate a retry with SSL_ERROR_WANT_ASYNC with this mode set if an asynchronous capable provider is used to perform cryptographic operations. See <b>SSL_get_error</b>(3).</dd> 
<dt>SSL_MODE_DTLS_SCTP_LABEL_LENGTH_BUG</dt> 
<dd>Older versions of OpenSSL had a bug in the computation of the label length used for computing the endpoint-pair shared secret. The bug was that the terminating zero was included in the length of the label. Setting this option enables this behaviour to allow interoperability with such broken implementations. Please note that setting this option breaks interoperability with correct implementations. This option only applies to DTLS over SCTP.</dd>
</dl>
<p>All modes are off by default except for SSL_MODE_AUTO_RETRY which is on by default since 1.1.1.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_mode()</b> and <b>SSL_set_mode()</b> return the new mode bit-mask after adding <b>mode</b>.</p>
<p><b>SSL_CTX_get_mode()</b> and <b>SSL_get_mode()</b> return the current bit-mask.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_read_ex</b>(3), <b>SSL_read</b>(3), <b>SSL_write_ex</b>(3) or <b>SSL_write</b>(3), <b>SSL_get_error</b>(3)</p> <h2>HISTORY</h2>
<p>SSL_MODE_ASYNC was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
