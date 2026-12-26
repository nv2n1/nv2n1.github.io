---
title: "sasl_dispose(3)"
name: "sasl_dispose"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_dispose/"
description: "sasl_dispose – Cyrus SASL documentation"
---

<p>sasl_dispose – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
void sasl_dispose(sasl_conn_t **pconn );</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_encode(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char * input,</b></dt> 
 
<dt><b>unsigned inputlen,</b></dt> 
 
<dt><b>const char ** output,</b></dt> 
 
<dt><b>unsigned * outputlen);</b></dt> 
<dd><b>sasl_dispose</b> is called when a SASL connection object is no longer needed. <p>Note that this is usually when the protocol session is done NOT when the authentication is done since a security layer may have been negotiated.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>conn</b> – is the SASL connection context</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>No return values</p> <h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;, <a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;#std-saslman-sasl_client_new-3&gt;,</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
