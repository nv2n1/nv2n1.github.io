---
title: "sasl_getrealm_t(3)"
name: "sasl_getrealm_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_getrealm_t/"
description: "sasl_getrealm_t – Cyrus SASL documentation"
---

<p>sasl_getrealm_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_getrealm_t(void *context,
    int id,
    const char **availrealms,
    const char **result)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_getrealm_t(void *context,</b></dt> 
 
<dt><b>int id,</b></dt> 
 
<dt><b>const char **availrealms,</b></dt> 
 
<dt><b>const char **result)</b></dt> 
<dd><b>sasl_getrealm_t()</b> is used when there is an interaction with SASL_CB_GETREALM as the type. <p>If a mechanism would use this callback, but it is not present, then the first realm listed is automatically selected. (Note that a mechanism may still force the existence of a getrealm callback by SASL_CB_GETREALM to its required_prompts list).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>context</b> – context from the callback record</li> <li><b>id</b> – callback ID (SASL_CB_GETREALM)</li> <li><b>availrealms</b> – A string list of the available realms. NULL terminated, may be empty.</li> <li><b>result</b> – The chosen realm. (a NUL terminated string)</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
