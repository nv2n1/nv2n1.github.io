---
title: "ne_get_server_hostport(3)"
name: "ne_get_server_hostport"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_get_server_hostport/"
description: "ne_set_useragent, ne_set_read_timeout, ne_set_connect_timeout, ne_get_scheme, ne_get_server_hostport – common properties for HTTP sessions"
---

<p>ne_set_useragent, ne_set_read_timeout, ne_set_connect_timeout, ne_get_scheme, ne_get_server_hostport – common properties for HTTP sessions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_session.h&gt;
void ne_set_useragent(ne_session *session, const char *product);
void ne_set_read_timeout(ne_session *session, int timeout);
void ne_set_connect_timeout(ne_session *session, int timeout);
const char *ne_get_scheme(ne_sesssion *session);
const char *ne_get_server_hostport(ne_sesssion *session);</code></pre><h2>DESCRIPTION</h2>
<p>The User-Agent request header is used to identify the software which generated the request for statistical or debugging purposes. neon does not send a User-Agent header unless a call is made to the <b>ne_set_useragent</b>. <b>ne_set_useragent</b> must be passed a product string conforming to RFC2616's product token grammar; of the form &quot;Product/Version&quot;.</p>
<p>When neon reads from a socket, by default the read operation will time out after 60 seconds, and the request will fail giving an <b>NE_TIMEOUT</b> error. To configure this timeout interval, call <b>ne_set_read_timeout</b> giving the desired number of seconds as the <i>timeout</i> parameter.</p>
<p>When a connection is being established to a server, normally only the system's TCP timeout handling will apply. To configure a specific (and probably shorter) timeout, the <b>ne_set_connect_timeout</b> can be used, giving the desired number of seconds as the <i>timeout</i> parameter. If 0 is passed, then the default behaviour of using the system TCP timeout will be used.</p>
<p>The scheme used to initially create the session will be returned by <b>ne_get_scheme</b>.</p>
<p>The hostport pair with which the session is associated will be returned by the <b>ne_get_server_hostport</b>; for example www.example.com:8080. Note that the :port will be omitted if the default port for the scheme is used.</p> <h2>EXAMPLES</h2>
<p>Set a user-agent string:</p>
 <pre>ne_session *sess = ne_session_create(...);
ne_set_useragent(sess, &quot;MyApplication/2.1&quot;);</pre> <p>Set a 30 second read timeout:</p>
 <pre>ne_session *sess = ne_session_create(...);
ne_set_read_timeout(sess, 30);</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_session_flag/">ne_set_session_flag</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
