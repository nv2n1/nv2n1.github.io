---
title: "ne_close_connection(3)"
name: "ne_close_connection"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_close_connection/"
description: "ne_session_create, ne_close_connection, ne_session_destroy – set up HTTP sessions"
---

<p>ne_session_create, ne_close_connection, ne_session_destroy – set up HTTP sessions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_session.h&gt;
ne_session *ne_session_create(const char *scheme, const char *host, unsigned int port);
void ne_close_connection(ne_session *session);
void ne_session_destroy(ne_session *session);</code></pre><h2>DESCRIPTION</h2>
<p>An <b>ne_session</b> object represents an HTTP session - a logical grouping of a sequence of HTTP requests made to a certain server. Any requests made using the session can use a persistent connection, share cached authentication credentials and any other common attributes.</p>
<p>A new HTTP session is created using the <b>ne_session_create</b> function; the <i>host</i> and <i>port</i> parameters specify the origin server to use, along with the <i>scheme</i> (usually &quot;http&quot;). Before the first use of <b>ne_session_create</b> in a process, <b><a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a></b>(3) must have been called to perform any global initialization needed by any libraries used by neon.</p>
<p>To enable SSL/TLS for the session, pass the string &quot;https&quot; as the <i>scheme</i>, and either register a certificate verification function (see <b><a href="/docs/linux/man/3-ne_ssl_set_verify/">ne_ssl_set_verify</a></b>(3)) or trust the appropriate certificate (see <b><a href="/docs/linux/man/3-ne_ssl_trust_cert/">ne_ssl_trust_cert</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_trust_default_ca/">ne_ssl_trust_default_ca</a></b>(3)).</p>
<p>The <i>host</i> parameter must follow the &quot;host&quot; grammar in <b>Section 3.2.2 of RFC 3986</b>[1], which can be an IP-literal or registered (DNS) hostname. Valid examples of each: &quot;198.51.100.42&quot; (IPv4 literal address), &quot;[2001:db8::42]&quot; (IPv6 literal, which <i>MUST</i> be enclosed in square brackets), or &quot;www.example.com&quot; (DNS hostname). The <b>RFC 6874</b>[2] syntax for scoped IPv6 link-local literal addresses is also permitted, for example &quot;[fe80::1%25eth0]&quot;.</p>
<p>The <i>scheme</i> parameter is used to determine the URI for resources identified during request handling. Other than special handling of the string &quot;https&quot;, no other interpretation or checking of the <i>scheme</i> is performed. For example, if an HTTP-to-FTP proxy is configured, a scheme of &quot;ftp&quot; could be used to access resources.</p>
<p>To use a proxy server for the session, it must be configured (see <b><a href="/docs/linux/man/3-ne_session_proxy/">ne_session_proxy</a></b>(3)) before any requests are created from session object.</p>
<p>Further per-session options may be changed using the <b><a href="/docs/linux/man/3-ne_set_session_flag/">ne_set_session_flag</a></b>(3) interface.</p>
<p>If it is known that the session will not be used for a significant period of time, <b>ne_close_connection</b> can be called to close the connection, if one remains open. Use of this function is entirely optional, but it must not be called if there is a request active using the session.</p>
<p>Once a session has been completed, <b>ne_session_destroy</b> must be called to destroy the resources associated with the session. Any subsequent use of the session pointer produces undefined behaviour. The session object must not be destroyed until after all associated request objects have been destroyed.</p> <h2>NOTES</h2>
<p>If a hostname is passed to <b>ne_session_create</b>, it will be resolved when the first request using the session is dispatched; a DNS resolution failure can only be detected at that time (using the NE_LOOKUP error code); see <b><a href="/docs/linux/man/3-ne_request_dispatch/">ne_request_dispatch</a></b>(3) for details.</p> <h2>RETURN VALUES</h2>
<p><b>ne_session_create</b> will return a pointer to a new session object (and never NULL).</p> <h2>EXAMPLES</h2>
<p>Create and destroy a session:</p>
 <pre>ne_session *sess;
sess = ne_session_create(&quot;http&quot;, &quot;host.example.com&quot;, 80);
/* ... use sess ... */
ne_session_destroy(sess);</pre> <h2>HISTORY</h2>
<p>The <i>scheme</i> passed to <b>ne_session_create</b> is lower-cased internally from neon 0.37.0 onward, so passing &quot;HtTpS&quot; and &quot;https&quot; are equivalent. In earlier releases, the scheme is case-sensitive.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_ssl_set_verify/">ne_ssl_set_verify</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_trust_cert/">ne_ssl_trust_cert</a></b>(3), <b><a href="/docs/linux/man/3-ne_sock_init/">ne_sock_init</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_session_flag/">ne_set_session_flag</a></b>(3), <b><a href="/docs/linux/man/3-ne_session_proxy/">ne_session_proxy</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Section 3.2.2 of RFC 3986</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc3986#section-3.2.2</p>
<dl> 
<dt> 2.</dt> 
<dd>RFC 6874</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc6874</p>
