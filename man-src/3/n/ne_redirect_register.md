---
title: "ne_redirect_register(3)"
name: "ne_redirect_register"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_redirect_register/"
description: "ne_redirect_register, ne_redirect_location – HTTP request redirect handling"
---

<p>ne_redirect_register, ne_redirect_location – HTTP request redirect handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_redirect.h&gt;
void ne_redirect_register(ne_session *sess);
const ne_uri *ne_redirect_location(ne_session *sess);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_redirect_register</b> function registers redirect handling for the session. If a valid redirect (with status code 3xx) response is processed, the request will fail with the NE_REDIRECT error code. The destination of the redirect can then be retrieved using <b>ne_redirect_location</b>.</p>
<p>If a redirect was processed, the <b>ne_redirect_location</b> function returns the destination URI of the redirect.</p> <h2>RETURN VALUE</h2>
<p><b>ne_redirect_location</b> returns NULL if no request has yet been processed, if the current request was not a redirect, or if the destination of the redirect could not be parsed or resolved. Otherwise it returns a pointer to an <b>ne_uri</b> object, which remains valid until another request is created for the session.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
