---
title: "sasl_auxprop_getctx(3)"
name: "sasl_auxprop_getctx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_auxprop_getctx/"
description: "sasl_auxprop_getctx – Cyrus SASL documentation"
---

<p>sasl_auxprop_getctx – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_auxprop_getctx(sasl_conn_t *conn)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_auxprop_getctx(sasl_conn_t *conn)</b></dt> 
<dd>Fetches an auxiliary property context for the connection on which the functions described in <a href="/docs/linux/man/3-sasl_auxprop/">sasl_auxprop</a>(3) &lt;#std-saslman-sasl_auxprop-3&gt; can operate.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>conn</b> – pointer to the <b>sasl_conn_t</b> for which the request is being made.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A pointer to the context on success. Returns NULL on failure.</dd>
</dl>
<dl> 
<dt><b>type sasl_conn_t</b></dt> 
<dd>Context for a SASL connection negotiation</dd>
</dl><h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_auxprop/">sasl_auxprop</a>(3) &lt;#std-saslman-sasl_auxprop-3&gt;, <a href="/docs/linux/man/3-sasl_auxprop_request/">sasl_auxprop_request</a>(3) &lt;#std-saslman-sasl_auxprop_request-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
