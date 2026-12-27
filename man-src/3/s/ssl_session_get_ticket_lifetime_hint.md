---
title: "SSL_SESSION_get_ticket_lifetime_hint(3)"
name: "ssl_session_get_ticket_lifetime_hint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_get_ticket_lifetime_hint/"
description: "SSL_SESSION_get0_ticket, SSL_SESSION_has_ticket, SSL_SESSION_get_ticket_lifetime_hint – get details about the ticket associated with a session"
---

<p>SSL_SESSION_get0_ticket, SSL_SESSION_has_ticket, SSL_SESSION_get_ticket_lifetime_hint – get details about the ticket associated with a session</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_SESSION_has_ticket(const SSL_SESSION *s);
 unsigned long SSL_SESSION_get_ticket_lifetime_hint(const SSL_SESSION *s);
 void SSL_SESSION_get0_ticket(const SSL_SESSION *s, const unsigned char **tick,
                              size_t *len);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_has_ticket()</b> returns 1 if there is a Session Ticket associated with this session, and 0 otherwise.</p>
<p>SSL_SESSION_get_ticket_lifetime_hint returns the lifetime hint in seconds associated with the session ticket.</p>
<p>SSL_SESSION_get0_ticket obtains a pointer to the ticket associated with a session. The length of the ticket is written to <b>*len</b>. If <b>tick</b> is non NULL then a pointer to the ticket is written to <b>*tick</b>. The pointer is only valid while the connection is in use. The session (and hence the ticket pointer) may also become invalid as a result of a call to <b>SSL_CTX_flush_sessions()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_SESSION_has_ticket()</b> returns 1 if session ticket exists or 0 otherwise.</p>
<p><b>SSL_SESSION_get_ticket_lifetime_hint()</b> returns the number of seconds.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>d2i_SSL_SESSION</b>(3), <b>SSL_SESSION_get_time</b>(3), <b>SSL_SESSION_free</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_has_ticket()</b>, <b>SSL_SESSION_get_ticket_lifetime_hint()</b> and <b>SSL_SESSION_get0_ticket()</b> functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
