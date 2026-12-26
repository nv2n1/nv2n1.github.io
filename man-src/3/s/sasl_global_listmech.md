---
title: "sasl_global_listmech(3)"
name: "sasl_global_listmech"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_global_listmech/"
description: "sasl_global_listmech – Cyrus SASL documentation"
---

<p>sasl_global_listmech – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
const char ** sasl_global_listmech();</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>const char **sasl_global_listmech();</b></dt> 
<dd><b>sasl_global_listmech</b> returns a null‐terminated array of strings that lists all mechanisms that are loaded by either the client or server side of the library.</dd>
</dl><h2>RETURN VALUE</h2>
<p>Returns a pointer to the array on success. NULL on failure (sasl library uninitialized).</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_server_init/">sasl_server_init</a>(3) &lt;#std-saslman-sasl_server_init-3&gt;, <a href="/docs/linux/man/3-sasl_listmech/">sasl_listmech</a>(3) &lt;#std-saslman-sasl_listmech-3&gt;, <a href="/docs/linux/man/3-sasl_client_init/">sasl_client_init</a>(3) &lt;#std-saslman-sasl_client_init-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
