---
title: "SSL_get_event_timeout(3)"
name: "ssl_get_event_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_event_timeout/"
description: "SSL_get_event_timeout – determine when an SSL object next needs to have events handled"
---

<p>SSL_get_event_timeout – determine when an SSL object next needs to have events handled</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_get_event_timeout(SSL *s, struct timeval *tv, int *is_infinite);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_get_event_timeout()</b> determines when the SSL object next needs to perform internal processing due to the passage of time.</p>
<p>All arguments are required; <i>tv</i> and <i>is_infinite</i> must be non-NULL.</p>
<p>Upon the successful return of <b>SSL_get_event_timeout()</b>, one of the following cases applies:</p>
<ul> <li>The SSL object has events which need to be handled immediately; The fields of <i>*tv</i> are set to 0 and <i>*is_infinite</i> is set to 0.</li> <li>The SSL object has events which need to be handled after some amount of time (relative to the time at which <b>SSL_get_event_timeout()</b> was called). <i>*tv</i> is set to the amount of time after which <b>SSL_handle_events</b>(3) should be called and <i>*is_infinite</i> is set to 0.</li> <li>There are currently no timer events which require handling in the future. The value of <i>*tv</i> is unspecified and <i>*is_infinite</i> is set to 1.</li>
</ul>
<p>This function is currently applicable only to DTLS and QUIC connection SSL objects. If it is called on any other kind of SSL object, it always outputs infinity. This is considered a success condition.</p>
<p>For DTLS, this function can be used instead of the older <b>DTLSv1_get_timeout</b>(3) function. Note that this function differs from <b>DTLSv1_get_timeout</b>(3) in that the case where no timeout is active is considered a success condition.</p>
<p>Note that the value output by a call to <b>SSL_get_event_timeout()</b> may change as a result of other calls to the SSL object.</p>
<p>Once the timeout expires, <b>SSL_handle_events</b>(3) should be called to handle any internal processing which is due; for more information, see <b>SSL_handle_events</b>(3).</p>
<p>Note that <b>SSL_get_event_timeout()</b> supersedes the older <b>DTLSv1_get_timeout</b>(3) function for all use cases.</p>
<p>If the call to <b>SSL_get_event_timeout()</b> fails, the values of <i>*tv</i> and <i>*is_infinite</i> may still be changed and their values become unspecified.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 on success and 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>SSL_handle_events</b>(3), <b>DTLSv1_get_timeout</b>(3), <b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_get_event_timeout()</b> function was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
