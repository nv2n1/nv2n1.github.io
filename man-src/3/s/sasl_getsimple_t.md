---
title: "sasl_getsimple_t(3)"
name: "sasl_getsimple_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_getsimple_t/"
description: "sasl_getsimple_t – Cyrus SASL documentation"
---

<p>sasl_getsimple_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_getsimple_t(void *context,
                    int id,
                    const char ** result,
                    unsigned * len);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_getsimple_t(void *context,</b></dt> 
 
<dt><b>int id,</b></dt> 
 
<dt><b>const char ** result,</b></dt> 
 
<dt><b>unsigned * len);</b></dt> 
<dd><b>sasl_getsimple_t</b> is used to retrieve simple things from the application. In practice this is authentication name, authorization name, and realm.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>context</b> – SASL connection context</li> <li><b>id</b> – <p>indicates which value is being requested. Possible values include:</p> </li>
</ul> <ul> <li>SASL_CB_USER ‐ Client user identity to login as</li> <li>SASL_CB_AUTHNAME ‐ Client authentication name</li> <li>SASL_CB_LANGUAGE ‐ Comma‐separated list of <b>RFC 1766</b> &lt;https://datatracker.ietf.org/doc/html/rfc1766.html&gt; languages</li> <li>SASL_CB_CNONCE ‐ Client‐nonce (for testing mostly)</li>
</ul>

<ul> <li><b>result</b> – value of the item requested</li> <li><b>len</b> – lenth of the result</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
