---
title: "SSL_is_init_finished(3)"
name: "ssl_is_init_finished"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_is_init_finished/"
description: "SSL_in_before, SSL_in_init, SSL_is_init_finished, SSL_in_connect_init, SSL_in_accept_init, SSL_get_state – retrieve information about the handshake state machine"
---

<p>SSL_in_before, SSL_in_init, SSL_is_init_finished, SSL_in_connect_init, SSL_in_accept_init, SSL_get_state – retrieve information about the handshake state machine</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_in_init(const SSL *s);
 int SSL_in_before(const SSL *s);
 int SSL_is_init_finished(const SSL *s);
 int SSL_in_connect_init(SSL *s);
 int SSL_in_accept_init(SSL *s);
 OSSL_HANDSHAKE_STATE SSL_get_state(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_in_init()</b> returns 1 if the SSL/TLS state machine is currently processing or awaiting handshake messages, or 0 otherwise.</p>
<p><b>SSL_in_before()</b> returns 1 if no SSL/TLS handshake has yet been initiated, or 0 otherwise.</p>
<p><b>SSL_is_init_finished()</b> returns 1 if the SSL/TLS connection is in a state where fully protected application data can be transferred or 0 otherwise.</p>
<p>Note that in some circumstances (such as when early data is being transferred) <b>SSL_in_init()</b>, <b>SSL_in_before()</b> and <b>SSL_is_init_finished()</b> can all return 0.</p>
<p><b>s</b> <b>MUST NOT</b> be NULL.</p>
<p><b>SSL_in_connect_init()</b> returns 1 if <b>s</b> is acting as a client and <b>SSL_in_init()</b> would return 1, or 0 otherwise.</p>
<p><b>SSL_in_accept_init()</b> returns 1 if <b>s</b> is acting as a server and <b>SSL_in_init()</b> would return 1, or 0 otherwise.</p>
<p><b>SSL_in_connect_init()</b> and <b>SSL_in_accept_init()</b> are implemented as macros.</p>
<p><b>SSL_get_state()</b> returns a value indicating the current state of the handshake state machine. OSSL_HANDSHAKE_STATE is an enumerated type where each value indicates a discrete state machine state. Note that future versions of OpenSSL may define more states so applications should expect to receive unrecognised state values. The naming format is made up of a number of elements as follows:</p>
<p><b>protocol</b>_ST_<b>role</b>_<b>message</b></p>
<p><b>protocol</b> is one of TLS or DTLS. DTLS is used where a state is specific to the DTLS protocol. Otherwise TLS is used.</p>
<p><b>role</b> is one of CR, CW, SR or SW to indicate &quot;client reading&quot;, &quot;client writing&quot;, &quot;server reading&quot; or &quot;server writing&quot; respectively.</p>
<p><b>message</b> is the name of a handshake message that is being or has been sent, or is being or has been processed.</p>
<p>Additionally there are some special states that do not conform to the above format. These are:</p>
<dl> 
<dt>TLS_ST_BEFORE</dt> 
<dd>No handshake messages have yet been sent or received.</dd> 
<dt>TLS_ST_OK</dt> 
<dd>Handshake message sending/processing has completed.</dd> 
<dt>TLS_ST_EARLY_DATA</dt> 
<dd>Early data is being processed</dd> 
<dt>TLS_ST_PENDING_EARLY_DATA_END</dt> 
<dd>Awaiting the end of early data processing</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>SSL_in_init()</b>, <b>SSL_in_before()</b>, <b>SSL_is_init_finished()</b>, <b>SSL_in_connect_init()</b> and <b>SSL_in_accept_init()</b> return values as indicated above.</p>
<p><b>SSL_get_state()</b> returns the current handshake state.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_read_early_data</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
