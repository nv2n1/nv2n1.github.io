---
title: "sasl_user_exists(3)"
name: "sasl_user_exists"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_user_exists/"
description: "sasl_user_exists – Cyrus SASL documentation"
---

<p>sasl_user_exists – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_user_exists( sasl_conn_t *conn,
                      const char *service,
                      const char *user_realm,
                      const char *user)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_user_exists( sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char *service,</b></dt> 
 
<dt><b>const char *user_realm,</b></dt> 
 
<dt><b>const char *user)</b></dt> 
<dd><b>sasl_user_exists</b> will check if a user exists on the server.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – the SASL context for this connection</li> <li><b>service</b> – Service name or NULL (for service name of connection context)</li> <li><b>user_realm</b> – Realm to check in or NULL (for default realm)</li> <li><b>user</b> – User name to check for existence.</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>,:saslman:<i><a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3)</i></p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
