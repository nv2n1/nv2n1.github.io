---
title: "sasl_server_userdb_setpass_t(3)"
name: "sasl_server_userdb_setpass_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_server_userdb_setpass_t/"
description: "sasl_server_userdb_setpass_t – Cyrus SASL documentation"
---

<p>sasl_server_userdb_setpass_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_server_userdb_setpass_t(sasl_conn_t *conn,
                                 void *context,
                                 const char *user,
                                 const char *pass,
                                 unsigned passlen,
                                 struct propctx *propctx,
                                 unsigned flags)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_server_userdb_setpass_t(sasl_conn_t *conn,</b></dt> 
 
<dt><b>void *context,</b></dt> 
 
<dt><b>const char *user,</b></dt> 
 
<dt><b>const char *pass,</b></dt> 
 
<dt><b>unsigned passlen,</b></dt> 
 
<dt><b>struct propctx *propctx,</b></dt> 
 
<dt><b>unsigned flags)</b></dt> 
<dd><b>sasl_server_userdb_setpass_t</b> is used to store or change a plaintext password in the callback‐supplier’s user database.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection</li> <li><b>context</b> – context from the callback record</li> <li><b>user</b> – NUL terminated user name with <i>user@realm</i> syntax</li> <li><b>pass</b> – password to check (may not be NUL terminated)</li> <li><b>passlen</b> – length of the password</li> <li><b>propctx</b> – Auxilliary Properties (not stored)</li> <li><b>flags</b> – These are the same flags that are passed to <a href="/docs/linux/man/3-sasl_setpass/">sasl_setpass</a>(3) &lt;#std-saslman-sasl_setpass-3&gt;, and are documented on that man page.</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_server_userdb_checkpass_t/">sasl_server_userdb_checkpass_t</a>(3) &lt;#std-saslman-sasl_server_userdb_checkpass_t-3&gt;, <a href="/docs/linux/man/3-sasl_setpass/">sasl_setpass</a>(3) &lt;#std-saslman-sasl_setpass-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
