---
title: "sasl_checkapop(3)"
name: "sasl_checkapop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_checkapop/"
description: "sasl_checkapop – Cyrus SASL documentation"
---

<p>sasl_checkapop – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_checkapop(sasl_conn_t *conn,
                 const char *challenge,
                 unsigned challen,
                 const char *response,
                 unsigned resplen)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_checkapop(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char *challenge,</b></dt> 
 
<dt><b>unsigned challen,</b></dt> 
 
<dt><b>const char *response,</b></dt> 
 
<dt><b>unsigned resplen)</b></dt> 
<dd><b>sasl_checkapop</b> will check an APOP challenge/response. APOP is an optional POP3 (<b>RFC 1939</b> &lt;https://datatracker.ietf.org/doc/html/rfc1939.html&gt;) authentication command which uses a shared secret (password). The password is stored in the SASL secrets database. For information on the SASL shared secrets database see the System Administrators Guide &lt;#sysadmin&gt;. <p>If called with a NULL challenge, sasl_checkapop() will check to see if the APOP mechanism is enabled.</p> </dd>
</dl><h2>RETURN VALUE</h2>
<p>sasl_checkapop returns an integer which corresponds to one of the following codes. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates that the authentication is complete. All other return codes indicate errors and should either be handled or the authentication session should be quit. See <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; for meanings of return codes.</p> <h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;, <b>RFC 1939</b> &lt;https://datatracker.ietf.org/doc/html/rfc1939.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
