---
title: "SSL_INCOMING_STREAM_POLICY_REJECT(3)"
name: "ssl_incoming_stream_policy_reject"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_incoming_stream_policy_reject/"
description: "SSL_set_incoming_stream_policy, SSL_INCOMING_STREAM_POLICY_AUTO, SSL_INCOMING_STREAM_POLICY_ACCEPT, SSL_INCOMING_STREAM_POLICY_REJECT – manage the QUIC incoming stream policy"
---

<p>SSL_set_incoming_stream_policy, SSL_INCOMING_STREAM_POLICY_AUTO, SSL_INCOMING_STREAM_POLICY_ACCEPT, SSL_INCOMING_STREAM_POLICY_REJECT – manage the QUIC incoming stream policy</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 #define SSL_INCOMING_STREAM_POLICY_AUTO
 #define SSL_INCOMING_STREAM_POLICY_ACCEPT
 #define SSL_INCOMING_STREAM_POLICY_REJECT
 int SSL_set_incoming_stream_policy(SSL *conn, int policy,
                                           uint64_t app_error_code);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set_incoming_stream_policy()</b> policy changes the incoming stream policy for a QUIC connection. Depending on the policy configured, OpenSSL QUIC may automatically reject incoming streams initiated by the peer. This is intended to ensure that legacy applications using single-stream operation with a default stream on a QUIC connection SSL object are not passed remotely-initiated streams by a peer which those applications are not prepared to handle.</p>
<p><i>app_error_code</i> is an application error code which will be used in any QUIC <b>STOP_SENDING</b> or <b>RESET_STREAM</b> frames generated to implement the policy. The default application error code is 0.</p>
<p>The valid values for <i>policy</i> are:</p>
<dl> 
<dt>SSL_INCOMING_STREAM_POLICY_AUTO</dt> 
<dd>This is the default setting. Incoming streams are accepted according to the following rules:</dd>
</dl> <ul> <li>If the default stream mode (configured using <b>SSL_set_default_stream_mode</b>(3)) is set to <b>SSL_DEFAULT_STREAM_MODE_AUTO_BIDI</b> (the default) or <b>SSL_DEFAULT_STREAM_MODE_AUTO_UNI</b>, the incoming stream is rejected.</li> <li>Otherwise (where the default stream mode is <b>SSL_DEFAULT_STREAM_MODE_NONE</b>), the application is assumed to be stream aware, and the incoming stream is accepted.</li>
</ul> 
<dl> 
<dt>SSL_INCOMING_STREAM_POLICY_ACCEPT</dt> 
<dd>Always accept incoming streams, allowing them to be dequeued using <b>SSL_accept_stream</b>(3).</dd> 
<dt>SSL_INCOMING_STREAM_POLICY_REJECT</dt> 
<dd>Always reject incoming streams.</dd>
</dl>
<p>Where an incoming stream is rejected, it is rejected immediately and it is not possible to gain access to the stream using <b>SSL_accept_stream</b>(3). The stream is rejected using QUIC <b>STOP_SENDING</b> and <b>RESET_STREAM</b> frames as appropriate.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 on success and 0 on failure.</p>
<p>This function fails if called on a QUIC stream SSL object, or on a non-QUIC SSL object.</p> <h2>SEE ALSO</h2>
<p><b>SSL_set_default_stream_mode</b>(3), <b>SSL_accept_stream</b>(3)</p> <h2>HISTORY</h2>
<p><b>SSL_set_incoming_stream_policy()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
