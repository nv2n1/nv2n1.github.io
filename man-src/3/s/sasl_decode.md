---
title: "sasl_decode(3)"
name: "sasl_decode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_decode/"
description: "sasl_decode – Cyrus SASL documentation"
---

<p>sasl_decode – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_decode(sasl_conn_t *conn,
               const char * input,
                unsigned inputlen,
               const char ** output,
               unsigned * outputlen);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_decode(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char * input,</b></dt> 
 
<dt><b>unsigned inputlen,</b></dt> 
 
<dt><b>const char ** output,</b></dt> 
 
<dt><b>unsigned * outputlen);</b></dt> 
<dd><b>sasl_decode</b> decodes data received. After successful authentication this function should be called on all data received. It decodes the data from encrypted or signed form to plain data. If there was no security layer negotiated the <i>output</i> is identical to the <i>input</i>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>output</b> – contains the decoded data and is allocated/freed by the library.</li> <li><b>outputlen</b> – length of <i>output</i>.</li>
</ul>
<p>One should not give sasl_decode more data than the negotiated <i>maxbufsize</i> (see <a href="/docs/linux/man/3-sasl_getprop/">sasl_getprop</a>(3) &lt;#std-saslman-sasl_getprop-3&gt;).</p>
<p>Note that sasl_decode can succeed and outputlen can be zero. If this is the case simply wait for more data and call sasl_decode again.</p><h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_encode/">sasl_encode</a>(3) &lt;#std-saslman-sasl_encode-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
