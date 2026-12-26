---
title: "sasl_chalprompt_t(3)"
name: "sasl_chalprompt_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_chalprompt_t/"
description: "sasl_chalprompt_t – Cyrus SASL documentation"
---

<p>sasl_chalprompt_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/prop.h&gt;
int sasl_chalprompt_t(void *context, int id,
    const char *challenge,
    const char *prompt, const char *defresult,
    const char **result, unsigned *len)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_chalprompt_t(void *context,</b></dt> 
 
<dt><b>int id,</b></dt> 
 
<dt><b>const char *challenge,</b></dt> 
 
<dt><b>const char *prompt,</b></dt> 
 
<dt><b>const char *defresult,</b></dt> 
 
<dt><b>const char **result,</b></dt> 
 
<dt><b>unsigned *len)</b></dt> 
<dd><b>sasl_chalprompt_t</b> is used to prompt for input in response to a server challenge.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>context</b> – is the context from the callback record</li> <li><b>id</b> – is the callback id (either SASL_CB_ECHOPROMPT or SASL_CB_NOECHOPROMPT)</li> <li><b>challenge</b> – the server’s challenge</li> <li><b>prompt</b> – A prompt for the user</li> <li><b>defresult</b> – Default result (may be NULL)</li> <li><b>len</b> – Length of the user’s response.</li>
</ul>
<dl> 
<dt><b>Result</b></dt> 
<dd>The user’s response (a NUL terminated string) or SASL error code.</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>The user’s response (NUL terminated), or a SASL error code. See <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
