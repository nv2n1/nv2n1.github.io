---
title: "DTLSv1_get_timeout(3)"
name: "dtlsv1_get_timeout"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dtlsv1_get_timeout/"
description: "DTLSv1_get_timeout – determine when a DTLS or QUIC SSL object next needs a timeout event to be handled"
---

<p>DTLSv1_get_timeout – determine when a DTLS or QUIC SSL object next needs a timeout event to be handled</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int DTLSv1_get_timeout(SSL *s, struct timeval *tv);</code></pre><h2>DESCRIPTION</h2>
<p><b>DTLSv1_get_timeout()</b> can be used on a DTLS or QUIC SSL object to determine when the SSL object next needs to perform internal processing due to the passage of time.</p>
<p>Calling <b>DTLSv1_get_timeout()</b> results in <i>*tv</i> being written with an amount of time left before the SSL object needs have <b>DTLSv1_handle_timeout()</b> called on it. If the SSL object needs to be ticked immediately, <i>*tv</i> is zeroed and the function succeeds, returning 1. If no timeout is currently active, this function returns 0.</p>
<p>This function is only applicable to DTLS and QUIC objects. It fails if called on any other kind of SSL object.</p>
<p>Note that the value output by a call to <b>DTLSv1_get_timeout()</b> may change as a result of other calls to the SSL object.</p>
<p>Once the timeout expires, <b>DTLSv1_handle_timeout()</b> should be called to handle any internal processing which is due; for more information, see <b>DTLSv1_handle_timeout</b>(3).</p>
<p><b>SSL_get_event_timeout</b>(3) supersedes all use cases for this function and may be used instead of it.</p> <h2>RETURN VALUES</h2>
<p>On success, writes a duration to <i>*tv</i> and returns 1.</p>
<p>Returns 0 on failure, or if no timeout is currently active.</p> <h2>SEE ALSO</h2>
<p><b>DTLSv1_handle_timeout</b>(3), <b>SSL_get_event_timeout</b>(3), <b>ssl</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
