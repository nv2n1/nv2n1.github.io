---
title: "sasl_getsecret_t(3)"
name: "sasl_getsecret_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_getsecret_t/"
description: "sasl_getsecret_t – Cyrus SASL documentation"
---

<p>sasl_getsecret_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_getsecret_t(sasl_conn_t *conn,
                    void *context,
                    int id,
                    sasl_secret_t ** psecret);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_getsecret_t(sasl_conn_t *conn,</b></dt> 
 
<dt><b>void *context,</b></dt> 
 
<dt><b>int id,</b></dt> 
 
<dt><b>sasl_secret_t ** psecret);</b></dt> 
<dd><b>sasl_getsecret_t()</b> is used to retrieve the secret from the application. A sasl_secret_t should be allocated to length <i>sizeof(sasl_secret_t) + &lt;length of secret&gt;</i>. It has two fields: <i>len</i> which is the length of the secret in bytes and <i>data</i> which contains the secret itself (does not need to be null terminated).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>conn</b> – is the SASL connection context</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
