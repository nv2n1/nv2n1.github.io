---
title: "SSL_SESSION_set1_alpn_selected(3)"
name: "ssl_session_set1_alpn_selected"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_set1_alpn_selected/"
description: "SSL_SESSION_get0_hostname, SSL_SESSION_set1_hostname, SSL_SESSION_get0_alpn_selected, SSL_SESSION_set1_alpn_selected – get and set SNI and ALPN data associated with a session"
---

<p>SSL_SESSION_get0_hostname, SSL_SESSION_set1_hostname, SSL_SESSION_get0_alpn_selected, SSL_SESSION_set1_alpn_selected – get and set SNI and ALPN data associated with a session</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 const char *SSL_SESSION_get0_hostname(const SSL_SESSION *s);
 int SSL_SESSION_set1_hostname(SSL_SESSION *s, const char *hostname);
 void SSL_SESSION_get0_alpn_selected(const SSL_SESSION *s,
                                     const unsigned char **alpn,
                                     size_t *len);
 int SSL_SESSION_set1_alpn_selected(SSL_SESSION *s, const unsigned char *alpn,
                                    size_t len);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_get0_hostname()</b> retrieves the Server Name Indication (SNI) value that was sent by the client when the session was created if the server acknowledged the client's SNI extension by including an empty SNI extension in response. Otherwise NULL is returned.</p>
<p>The value returned is a pointer to memory maintained within <b>s</b> and should not be free'd.</p>
<p><b>SSL_SESSION_set1_hostname()</b> sets the SNI value for the hostname to a copy of the string provided in hostname.</p>
<p><b>SSL_SESSION_get0_alpn_selected()</b> retrieves the selected ALPN protocol for this session and its associated length in bytes. The returned value of <b>*alpn</b> is a pointer to memory maintained within <b>s</b> and should not be free'd.</p>
<p><b>SSL_SESSION_set1_alpn_selected()</b> sets the ALPN protocol for this session to the value in <b>alpn</b> which should be of length <b>len</b> bytes. A copy of the input value is made, and the caller retains ownership of the memory pointed to by <b>alpn</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_get0_hostname()</b> returns the SNI string if available, or NULL if not.</p>
<p><b>SSL_SESSION_set1_hostname()</b> returns 1 on success or 0 on error.</p>
<p><b>SSL_SESSION_set1_alpn_selected()</b> returns 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>d2i_SSL_SESSION</b>(3), <b>SSL_SESSION_get_time</b>(3), <b>SSL_SESSION_free</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_set1_hostname()</b>, <b>SSL_SESSION_get0_alpn_selected()</b> and <b>SSL_SESSION_set1_alpn_selected()</b> functions were added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
