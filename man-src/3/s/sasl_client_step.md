---
title: "sasl_client_step(3)"
name: "sasl_client_step"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_client_step/"
description: "sasl_client_step – Cyrus SASL documentation"
---

<p>sasl_client_step – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_client_step(sasl_conn_t *conn,
               const char *serverin,
               unsigned serverinlen,
               sasl_interact_t ** prompt_need,
               const char ** clientout,
               unsigned * clientoutlen);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_client_step(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char *serverin,</b></dt> 
 
<dt><b>unsigned serverinlen,</b></dt> 
 
<dt><b>sasl_interact_t ** prompt_need,</b></dt> 
 
<dt><b>const char ** clientout,</b></dt> 
 
<dt><b>unsigned * clientoutlen);</b></dt> 
<dd><b>sasl_client_step()</b> performs a step in the authentication negotiation. It returns <b>SASL_OK</b> &lt;#c.SASL_OK&gt; if the whole negotiation is successful and <b>SASL_CONTINUE</b> &lt;#c.SASL_CONTINUE&gt; if this step is ok but at least one more step is needed. A client should not assume an authentication negotiation is successful just because the server signaled success via protocol (i.e. if the server said “. OK Authentication succeeded” in IMAP, sasl_client_step should still be called one more time with a <i>serverinlen</i> of zero. <p>If <b>SASL_INTERACT</b> &lt;#c.SASL_INTERACT&gt; is returned the library needs some values to be filled in before it can proceed. <i>The prompt_need</i> structure will be filled in with requests. The application should fulfill these requests and call sasl_client_start again with identical parameters (the <i>prompt_need</i> parameter will be the same pointer as before but filled in by the application).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>serverin</b> – is the data given by the server (decoded if the protocol encodes requests sent over the wire)</li> <li><b>serverinlen</b> – is the length of <i>serverin</i></li> <li><b>clientout</b> – is created. It is the initial client response to send to the server. It is the job of the client to send it over the network to the server. Any protocol specific encoding (such as base64 encoding) nec‐ essary needs to be done by the client.</li> <li><b>clientoutlen</b> – length of <i>clientout</i>.</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_CONTINUE</b> &lt;#c.SASL_CONTINUE&gt; indicates success and that there are more steps needed in the authentication. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates that the authentication is complete.</p>
<p>Other return codes indicate errors and should either be handled or the authentication session should be quit.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_client_init/">sasl_client_init</a>(3) &lt;#std-saslman-sasl_client_init-3&gt;, <a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;#std-saslman-sasl_client_new-3&gt;, <a href="/docs/linux/man/3-sasl_client_start/">sasl_client_start</a>(3) &lt;#std-saslman-sasl_client_start-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
