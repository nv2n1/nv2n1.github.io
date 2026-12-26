---
title: "sasl_getprop(3)"
name: "sasl_getprop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_getprop/"
description: "sasl_getprop – Cyrus SASL documentation"
---

<p>sasl_getprop – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_getprop(sasl_conn_t *conn,
                int propnum,
                const void ** pvalue);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_getprop(sasl_conn_t *conn,</b></dt> 
 
<dt><b>int propnum,</b></dt> 
 
<dt><b>const void ** pvalue);</b></dt> 
<dd><b>sasl_getprop</b> gets the value of a SASL property. For example after successful authentication a server may wish to know the authorization name. Or a client application may wish to know the strength of the negotiated security layer.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>propnum</b> – is the identifier for the property requested</li> <li><b>pvalue</b> – <p>is filled on success. List of properties:</p> </li>
</ul> <ul> <li>SASL_USERNAME ‐ pointer to NUL terminated user name</li> <li></li>
</ul> <dl> 
<dt><b>SASL_SSF ‐ security layer security strength factor,</b></dt> 
<dd>if 0, call to <a href="/docs/linux/man/3-sasl_encode/">sasl_encode</a>(3) &lt;#std-saslman-sasl_encode-3&gt;, <a href="/docs/linux/man/3-sasl_decode/">sasl_decode</a>(3) &lt;#std-saslman-sasl_decode-3&gt; unnecessary</dd>
</dl>
<ul> <li>SASL_MAXOUTBUF ‐ security layer max output buf unsigned</li> <li>SASL_DEFUSERREALM ‐ server authentication realm used</li> <li>SASL_GETOPTCTX ‐ context for getopt callback</li> <li>SASL_IPLOCALPORT ‐ local address string</li> <li>SASL_IPREMOTEPORT ‐ remote address string</li> <li>SASL_SERVICE ‐ service passed to <i>sasl_*_new</i></li> <li>SASL_SERVERFQDN ‐ serverFQDN passed to <i>sasl_*_new</i></li> <li></li>
</ul> <dl> 
<dt><b>SASL_AUTHSOURCE ‐ name of auth source last used, useful for failed</b></dt> 
<dd>authentication tracking</dd>
</dl>
<ul> <li>SASL_MECHNAME ‐ active mechanism name, if any</li> <li>SASL_PLUGERR ‐ similar to <i>sasl_errdetail</i></li>
</ul>

<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;, <a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;#std-saslman-sasl_client_new-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
