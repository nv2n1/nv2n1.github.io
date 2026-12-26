---
title: "sasl_idle(3)"
name: "sasl_idle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_idle/"
description: "sasl_idle – Cyrus SASL documentation"
---

<p>sasl_idle – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_idle( sasl_conn_t *conn)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_idle(sasl_conn_t &lt;#c.sasl_conn_t&gt; *conn)</b></dt> 
<dd><b>sasl_idle()</b> may be called during an idle period to allow the SASL library or any mechanisms to perform any necessary precalculation.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>conn</b> – may be NULL to do precalculation prior to a connection taking place.</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>Returns 1 if action was taken, 0 if no action was taken.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i></p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
