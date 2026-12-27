---
title: "DTLSv1_handle_timeout(3)"
name: "dtlsv1_handle_timeout"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dtlsv1_handle_timeout/"
description: "DTLSv1_handle_timeout – handle a pending timeout event for a DTLS or QUIC SSL object"
---

<p>DTLSv1_handle_timeout – handle a pending timeout event for a DTLS or QUIC SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int DTLSv1_handle_timeout(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p><b>DTLSv1_handle_timeout()</b> handles any timeout events which have become pending on a DTLS or QUIC SSL object.</p>
<p>Use <b>DTLSv1_get_timeout</b>(3) or <b>SSL_get_event_timeout</b>(3) to determine when to call <b>DTLSv1_handle_timeout()</b>.</p>
<p>This function is only applicable to DTLS or QUIC SSL objects. It returns 0 if called on any other kind of SSL object.</p>
<p><b>SSL_handle_events</b>(3) supersedes all use cases for this function and may be used instead of it.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 if there was a pending timeout event and it was handled successfully.</p>
<p>Returns 0 if there was no pending timeout event, or if the SSL object is not a DTLS or QUIC object.</p>
<p>Returns -1 if there was a pending timeout event but it could not be handled successfully.</p> <h2>SEE ALSO</h2>
<p><b>DTLSv1_get_timeout</b>(3), <b>SSL_handle_events</b>(3), <b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
