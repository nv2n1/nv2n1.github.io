---
title: "SSL_SESSION_set_timeout(3)"
name: "ssl_session_set_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_set_timeout/"
description: "SSL_SESSION_get_time, SSL_SESSION_set_time, SSL_SESSION_get_timeout, SSL_SESSION_set_timeout, SSL_SESSION_get_time_ex, SSL_SESSION_set_time_ex, SSL_get_time, SSL_set_time, SSL_get_timeout, SSL_set_timeout – retrieve and manipulate session time and timeout settings"
---

<p>SSL_SESSION_get_time, SSL_SESSION_set_time, SSL_SESSION_get_timeout, SSL_SESSION_set_timeout, SSL_SESSION_get_time_ex, SSL_SESSION_set_time_ex, SSL_get_time, SSL_set_time, SSL_get_timeout, SSL_set_timeout - retrieve and manipulate session time and timeout settings</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 long SSL_SESSION_get_timeout(const SSL_SESSION *s);
 long SSL_SESSION_set_timeout(SSL_SESSION *s, long tm);
 long SSL_get_timeout(const SSL_SESSION *s);
 long SSL_set_timeout(SSL_SESSION *s, long tm);
 time_t SSL_SESSION_get_time_ex(const SSL_SESSION *s);
 time_t SSL_SESSION_set_time_ex(SSL_SESSION *s, time_t tm);</code></pre><p>The following functions have been deprecated since OpenSSL 3.4, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> long SSL_SESSION_get_time(const SSL_SESSION *s);
 long SSL_SESSION_set_time(SSL_SESSION *s, long tm);
 long SSL_get_time(const SSL_SESSION *s);
 long SSL_set_time(SSL_SESSION *s, long tm);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_get_time_ex()</b> returns the time at which the session <b>s</b> was established. The time is given in seconds since the Epoch and therefore compatible to the time delivered by the <b>time()</b> call.</p>
<p><b>SSL_SESSION_set_time_ex()</b> replaces the creation time of the session <b>s</b> with the chosen value <b>tm</b>.</p>
<p><b>SSL_SESSION_get_timeout()</b> returns the timeout value set for session <b>s</b> in seconds.</p>
<p><b>SSL_SESSION_set_timeout()</b> sets the timeout value for session <b>s</b> in seconds to <b>tm</b>.</p>
<p><b>SSL_SESSION_get_time()</b> and <b>SSL_SESSION_set_time()</b> functions use the long datatype instead of time_t and are therefore deprecated due to not being Y2038-safe on 32 bit systems. Note that such systems still need to be configured to use 64 bit time_t to be able to avoid overflow in system time.</p>
<p>The <b>SSL_get_time()</b>, <b>SSL_set_time()</b>, <b>SSL_get_timeout()</b>, and <b>SSL_set_timeout()</b> functions are synonyms for the SSL_SESSION_*() counterparts.</p> <h2>NOTES</h2>
<p>Sessions are expired by examining the creation time and the timeout value. Both are set at creation time of the session to the actual time and the default timeout value at creation, respectively, as set by <b>SSL_CTX_set_timeout</b>(3). Using these functions it is possible to extend or shorten the lifetime of the session.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_get_time_ex()</b> and <b>SSL_SESSION_get_timeout()</b> return the currently valid values.</p>
<p><b>SSL_SESSION_set_time_ex()</b> returns time on success.</p>
<p><b>SSL_SESSION_set_timeout()</b> returns 1 on success.</p>
<p>If any of the function is passed the NULL pointer for the session <b>s</b>, 0 is returned.</p> <h2>BUGS</h2>
<p>The data type long is typically 32 bits on many systems, hence the old functions <b>SSL_SESSION_get_time()</b> and <b>SSL_SESSION_set_time()</b> are not always Y2038 safe.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_CTX_set_timeout</b>(3), <b>SSL_get_default_timeout</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>SSL_SESSION_get_time_ex()</b> and <b>SSL_SESSION_set_time_ex()</b> were added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
