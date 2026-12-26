---
title: "sasl_setprop(3)"
name: "sasl_setprop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_setprop/"
description: "sasl_setprop – Cyrus SASL documentation"
---

<p>sasl_setprop – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_setprop(sasl_conn_t *conn,
                int propnum,
                const void * pvalue)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_setprop(sasl_conn_t *conn,</b></dt> 
 
<dt><b>int propnum,</b></dt> 
 
<dt><b>const void * pvalue)</b></dt> 
<dd><b>sasl_setprop</b> sets the value of a SASL property. For example an application should tell the SASL library about any external negotiated security layer (i.e. TLS).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>propnum</b> – is the identifier for the property requested</li> <li><b>pvalue</b> – <p>contains a pointer to the data. It is the applications job to make sure this type is correct. This is an easy way to crash a program.</p> </li>
</ul> <ul> <li>SASL_AUTH_EXTERNAL ‐ external authentication ID (const char *)</li> <li>SASL_SSF_EXTERNAL ‐ external SSF active ‐‐ (sasl_ssf_t)</li> <li>SASL_DEFUSERREALM ‐ user realm (const char *)</li> <li>SASL_SEC_PROPS ‐ <i>sasl_security_properties_t</i> (may be freed after call)</li> <li></li>
</ul> <dl> 
<dt><b>SASL_IPLOCALPORT ‐ string describing the local ip and port in the form</b></dt> 
<dd>”a.b.c.d;p”, or “e:f:g:h:i:j:k:l;port”</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>SASL_IPREMOTEPORT ‐ string describing the remote ip and port in the form</b></dt> 
<dd>”a.b.c.d;p”, or “e:f:g:h:i:j:k:l;port”</dd>
</dl>

<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
