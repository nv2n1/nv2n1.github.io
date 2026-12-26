---
title: "sasl_encodev(3)"
name: "sasl_encodev"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_encodev/"
description: "sasl_encodev – Cyrus SASL documentation"
---

<p>sasl_encodev – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_encode(sasl_conn_t *conn,
                const char * input,
                unsigned inputlen,
                const char ** output,
                unsigned * outputlen);
int sasl_encodev(sasl_conn_t *conn,
                const struct iovec * invec,
                unsigned numiov,
                const char ** output,
                unsigned * outputlen);</code></pre><h2>DESCRIPTION</h2>
<p><b>sasl_encode</b> encodes data to be sent to be sent to a remote host who we’ve had a successful authentication session with. If there is a negotiated security the data in signed/encrypted and the output should be sent without modification to the remote host. If there is no security layer the output is identical to the input.</p>
<p><b>sasl_encodev</b> does the same, but for a <i>struct iovec</i> instead of a character buffer.</p> <dl> 
<dt><b>int sasl_encode(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char * input,</b></dt> 
 
<dt><b>unsigned inputlen,</b></dt> 
 
<dt><b>const char ** output,</b></dt> 
 
<dt><b>unsigned * outputlen);</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>output</b> – contains the decoded data and is allocated/freed by the library.</li> <li><b>outputlen</b> – length of <i>output</i>.</li>
</ul>

<dl> 
<dt><b>int sasl_encodev(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const struct iovec * invec,</b></dt> 
 
<dt><b>unsigned numiov,</b></dt> 
 
<dt><b>const char ** output,</b></dt> 
 
<dt><b>unsigned * outputlen);</b></dt> 

</dl>

<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – is the SASL connection context</li> <li><b>output</b> – contains the decoded data and is allocated/freed by the library.</li> <li><b>outputlen</b> – length of <i>output</i>.</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_decode/">sasl_decode</a>(3) &lt;#std-saslman-sasl_decode-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
