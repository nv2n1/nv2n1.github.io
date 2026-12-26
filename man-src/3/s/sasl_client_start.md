---
title: "sasl_client_start(3)"
name: "sasl_client_start"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_client_start/"
description: "sasl_client_start – Cyrus SASL documentation"
---

<p>sasl_client_start – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_client_start(sasl_conn_t * conn,
        const char * mechlist,
        sasl_interact_t ** prompt_need,
        const char ** clientout,
        unsigned * clientoutlen,
        const char ** mech);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_client_start(sasl_conn_t * conn,</b></dt> 
 
<dt><b>const char * mechlist,</b></dt> 
 
<dt><b>sasl_interact_t ** prompt_need,</b></dt> 
 
<dt><b>const char ** clientout,</b></dt> 
 
<dt><b>unsigned * clientoutlen,</b></dt> 
 
<dt><b>const char ** mech);</b></dt> 
<dd><b>sasl_client_start()</b> selects a mechanism for authentication and starts the authentication session. The mechlist is the list of mechanisms the client might like to use. The mech‐ anisms in the list are not necessarily supported by the client or even valid. SASL determines which of these to use based upon the security preferences specified earlier. The list of mechanisms is typically a list of mechanisms the server supports acquired from a capability request. <p>If <b>SASL_INTERACT</b> &lt;#c.SASL_INTERACT&gt; is returned the library needs some values to be filled in before it can proceed. The <i>prompt_need</i> structure will be filled in with requests. The application should fulfill these requests and call sasl_client_start again with identical parameters (the <i>prompt_need</i> parameter will be the same pointer as before but filled in by the application).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>mechlist</b> – is a list of mechanisms the server has available. Punctuation is ignored.</li> <li><b>prompt_need</b> – is filled in with a list of prompts needed to continue (if necessary).</li> <li><b>clientout</b> – <p>is created. It is the initial client response to send to the server. It is the job of the client to send it over the network to the server. Any protocol specific encoding (such as base64 encoding) necessary needs to be done by the client.</p> <p>If the protocol lacks client‐send‐first capability, then set clientout to NULL.</p> <p>If there is no initial client‐send, then *clientout will be set to NULL on return.</p>  </li> <li><b>clientoutlen</b> – length of <i>clientout</i>.</li> <li><b>mech</b> – contains the name of the chosen SASL mechanism (on success)</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_CONTINUE</b> &lt;#c.SASL_CONTINUE&gt; indicates success and that there are more steps needed in the authentication.</p>
<p>Other return codes indicate errors and should either be handled or the authentication session should be quit.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_client_init/">sasl_client_init</a>(3) &lt;#std-saslman-sasl_client_init-3&gt;, <a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;#std-saslman-sasl_client_new-3&gt;, <a href="/docs/linux/man/3-sasl_client_step/">sasl_client_step</a>(3) &lt;#std-saslman-sasl_client_step-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
