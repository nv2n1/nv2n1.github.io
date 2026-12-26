---
title: "sasl_server_start(3)"
name: "sasl_server_start"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_server_start/"
description: "sasl_server_start – Cyrus SASL documentation"
---

<p>sasl_server_start – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_server_start(sasl_conn_t * conn,
             const char * mech,
             const char * clientin,
             unsigned clientinlen,
             const char ** serverout,
             unsigned * serveroutlen);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_server_start(sasl_conn_t * conn,</b></dt> 
 
<dt><b>const char * mech,</b></dt> 
 
<dt><b>const char * clientin,</b></dt> 
 
<dt><b>unsigned * clientinlen,</b></dt> 
 
<dt><b>const char ** serverout,</b></dt> 
 
<dt><b>unsigned * serveroutlen);</b></dt> 
<dd><b>sasl_server_start()</b> begins the authentication with the mechanism specified with mech. This fails if the mechanism is not supported.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>mech</b> – is the mechanism name that the client requested</li> <li><b>clientin</b> – is the client initial response, NULL if the protocol lacks support for client‐send‐first or if the other end did not have an initial send. Note that no initial client send is distinct from an initial send of a null string, and the protocol MUST account for this difference.</li> <li><b>clientinlen</b> – is the length of initial response</li> <li><b>serverout</b> – is created by the plugin library. It is the initial server response to send to the client. This is allocated/freed by the library and it is the job of the client to send it over the network to the server. Also protocol specific encoding (such as base64 encoding) must needs to be done by the server.</li> <li><b>serveroutlen</b> – is set to the length of initial server challenge</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; is returned if the authentication is complete and the user is authenticated. <b>SASL_CONTINUE</b> &lt;#c.SASL_CONTINUE&gt; is returned if one or more steps are still required in the authentication.</p>
<p>All other return values indicate errors and should be handled or the authentication session should be quit.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_server_init/">sasl_server_init</a>(3) &lt;#std-saslman-sasl_server_init-3&gt;, <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;, <a href="/docs/linux/man/3-sasl_server_step/">sasl_server_step</a>(3) &lt;#std-saslman-sasl_server_step-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
