---
title: "sasl_server_step(3)"
name: "sasl_server_step"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_server_step/"
description: "sasl_server_step – Cyrus SASL documentation"
---

<p>sasl_server_step – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_server_step(sasl_conn_t *conn,
    const char *clientin,
    unsigned clientinlen,
    const char ** serverout,
    unsigned * serveroutlen);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_server_step(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char *clientin,</b></dt> 
 
<dt><b>unsigned clientinlen,</b></dt> 
 
<dt><b>const char ** serverout,</b></dt> 
 
<dt><b>unsigned * serveroutlen);</b></dt> 
<dd><b>sasl_server_step()</b> performs a step in the authentication negotiation. It returns <b>SASL_OK</b> &lt;#c.SASL_OK&gt; if the whole negotiation is successful and <b>SASL_CONTINUE</b> &lt;#c.SASL_CONTINUE&gt; if this step is ok but at least one more step is needed.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>clientin</b> – is the data given by the client (decoded if the protocol encodes requests sent over the wire)</li> <li><b>clientinlen</b> – is the length of <i>clientin</i></li> <li><b>serverout</b> – set by the library and should be sent to the client.</li> <li><b>serveroutlen</b> – length of <i>serverout</i>.</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_CONTINUE</b> &lt;#c.SASL_CONTINUE&gt; indicates success and that there are more steps needed in the authentication. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates that the authentication is complete.</p>
<p>Other return codes indicate errors and should either be handled or the authentication session should be quit.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_server_init/">sasl_server_init</a>(3) &lt;#std-saslman-sasl_server_init-3&gt;, <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;, <a href="/docs/linux/man/3-sasl_server_start/">sasl_server_start</a>(3) &lt;#std-saslman-sasl_server_start-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
