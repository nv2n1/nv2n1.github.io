---
title: "ne_get_error(3)"
name: "ne_get_error"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_get_error/"
description: "ne_get_error, ne_set_error – error handling for HTTP sessions"
---

<p>ne_get_error, ne_set_error – error handling for HTTP sessions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_session.h&gt;
const char *ne_get_error(ne_sesssion *session);
void ne_set_error(ne_sesssion *session, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The session error string is used to store any human-readable error information associated with any errors which occur whilst using the HTTP session.</p>
<p>The <b>ne_get_error</b> function returns the current session error string. This string persists only until it is changed by a subsequent operation on the session. If localisation was enabled at build time, and if necessary enabled at run-time if necessary using <b><a href="/docs/linux/man/3-ne_i18n_init/">ne_i18n_init</a></b>(3), the returned string may have been translated into the user's current locale.</p>
<p>The <b>ne_set_error</b> function can be used to set a new session error string, using a <b>printf</b>-style format string interface.</p> <h2>RETURN VALUE</h2>
<p><b>ne_set_error</b> returns a constant NUL-terminated string. In the default English locale, the returned string will <i>not</i> have a terminating “.” period character.</p> <h2>EXAMPLES</h2>
<p>Retrieve the current error string:</p>
 <pre>ne_session *sess = ne_session_create(...);
...
printf(&quot;Error was: %s\n&quot;, ne_get_error(sess));</pre> <p>Set a new error string:</p>
 <pre>ne_session *sess = ne_session_create(...);
...
ne_set_error(sess, &quot;Response missing header %s&quot;, &quot;somestring&quot;);</pre> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
