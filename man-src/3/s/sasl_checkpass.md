---
title: "sasl_checkpass(3)"
name: "sasl_checkpass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_checkpass/"
description: "sasl_checkpass – Cyrus SASL documentation"
---

<p>sasl_checkpass – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_checkpass(sasl_conn_t *conn,
                 const char *user,
                 unsigned userlen,
                 const char *pass,
                 unsigned passlen);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_checkpass(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char *user,</b></dt> 
 
<dt><b>unsigned userlen,</b></dt> 
 
<dt><b>const char *pass,</b></dt> 
 
<dt><b>unsigned passlen)</b></dt> 
<dd><b>sasl_checkpass</b> will check a plaintext password. This is needed for protocols that had a login method before SASL (for example the LOGIN command in IMAP). The password is checked with the pwcheck_method. See <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt; for information on how this parameter is set.</dd>
</dl><h2>RETURN VALUE</h2>
<p>sasl_checkpass returns an integer which corresponds to one of the following codes. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates that the authentication is complete. All other return codes indicate errors and should either be handled or the authentication session should be quit. See <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; for meanings of return codes.</p> <h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_setpass/">sasl_setpass</a>(3) &lt;#std-saslman-sasl_setpass-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
