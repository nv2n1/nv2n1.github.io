---
title: "sasl_auxprop_request(3)"
name: "sasl_auxprop_request"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_auxprop_request/"
description: "sasl_auxprop_request – Cyrus SASL documentation"
---

<p>sasl_auxprop_request – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_auxprop_request(sasl_conn_t *conn, const char ** propnames)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_auxprop_request(sasl_conn_t &lt;#c.sasl_conn_t&gt; *conn, const char **propnames)</b></dt> 
<dd><b>sasl_auxprop_request</b> will request that the SASL library obtain properties from any auxiliary property plugins that might be installed (such as the user’s home directory from an LDAP server for example). Such lookup occurs just after username canonicalization is complete. Therefore, the request should be made before the call to <a href="/docs/linux/man/3-sasl_server_start/">sasl_server_start</a>(3) &lt;#std-saslman-sasl_server_start-3&gt;, but after the call to <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – the <b>sasl_conn_t</b> &lt;#c.sasl_conn_t&gt; for which the request is being made.</li> <li><b>propnames</b> – a NULL-terminated array of property names to request. Note that this array must persist until a call to <a href="/docs/linux/man/3-sasl_dispose/">sasl_dispose</a>(3) &lt;#std-saslman-sasl_dispose-3&gt; on the <b>sasl_conn_t</b> &lt;#c.sasl_conn_t&gt;.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Returns <b>SASL_OK</b> &lt;#c.SASL_OK&gt; on success. See <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; for meanings of other return codes.</dd>
</dl>
<h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_auxprop/">sasl_auxprop</a>(3) &lt;#std-saslman-sasl_auxprop-3&gt;, <a href="/docs/linux/man/3-sasl_auxprop_getctx/">sasl_auxprop_getctx</a>(3) &lt;#std-saslman-sasl_auxprop_getctx-3&gt;, <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;, <a href="/docs/linux/man/3-sasl_server_start/">sasl_server_start</a>(3) &lt;#std-saslman-sasl_server_start-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
