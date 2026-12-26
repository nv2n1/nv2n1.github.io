---
title: "sasl_setpass(3)"
name: "sasl_setpass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_setpass/"
description: "sasl_setpass – Cyrus SASL documentation"
---

<p>sasl_setpass – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_setpass(sasl_conn_t *conn,
                 const char *user,
                 const char *pass, unsigned passlen,
                  const char *oldpass, unsigned oldpasslen,
                  unsigned flags)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_setpass(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char *user,</b></dt> 
 
<dt><b>const char *pass, unsigned passlen,</b></dt> 
 
<dt><b>const char *oldpass, unsigned oldpasslen,</b></dt> 
 
<dt><b>unsigned flags)</b></dt> 
<dd><b>sasl_setpass</b> will set passwords in the sasldb, and trigger the setpass callbacks for all available mechanisms.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>user</b> – is the username to set the password for</li> <li><b>pass</b> – the password to set</li> <li><b>passlen</b> – length of the password to set (<i>pass</i>)</li> <li><b>oldpass</b> – optional. The old password.</li> <li><b>oldpasslen</b> – optional. The old password length.</li> <li><b>flags</b> – <p>are flags including <i>SASL_SET_CREATE</i> and <i>SASL_SET_DISABLE</i> (to cause the creating of nonexistent accounts and the disabling of an account, respectively)</p> <p><i>oldpass</i> and <i>oldpasslen</i> are unused in the Cyrus SASL implementation, though are passed on to any mechanisms that may require them.</p>  </li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_checkpass/">sasl_checkpass</a>(3) &lt;#std-saslman-sasl_checkpass-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
