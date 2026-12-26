---
title: "sasl_client_init(3)"
name: "sasl_client_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_client_init/"
description: "sasl_client_init – Cyrus SASL documentation"
---

<p>sasl_client_init – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_client_init(const  sasl_callback_t *callbacks )</code></pre><h2>DESCRIPTION</h2>
<p><b>sasl_client_init</b> initializes SASL.</p>
<p>It must be called before any calls to <a href="/docs/linux/man/3-sasl_client_start/">sasl_client_start</a>(3) &lt;#std-saslman-sasl_client_start-3&gt;. This call initializes all SASL client drivers (e.g. authentication mechanisms). These are usually found in the <i>/usr/lib/sasl2</i> directory but the directory may be overridden with the <i>SASL_PATH</i> environment variable.</p> <h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>The following return codes indicate errors and should either be handled or the authentication session should be quit:</p> <ul> <li><b>SASL_BADVERS</b> &lt;#c.SASL_BADVERS&gt;: Mechanism version mismatch</li> <li><b>SASL_BADPARAM</b> &lt;#c.SASL_BADPARAM&gt;: Error in config file</li> <li><b>SASL_NOMEM</b> &lt;#c.SASL_NOMEM&gt;: Not enough memory to complete operation</li>
</ul><h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;#std-saslman-sasl_client_new-3&gt;, <a href="/docs/linux/man/3-sasl_client_start/">sasl_client_start</a>(3) &lt;#std-saslman-sasl_client_start-3&gt;, <a href="/docs/linux/man/3-sasl_client_step/">sasl_client_step</a>(3) &lt;#std-saslman-sasl_client_step-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
