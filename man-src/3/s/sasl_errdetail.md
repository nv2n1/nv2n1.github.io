---
title: "sasl_errdetail(3)"
name: "sasl_errdetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_errdetail/"
description: "sasl_errdetail – Cyrus SASL documentation"
---

<p>sasl_errdetail – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
const char *sasl_errdetail( sasl_conn_t *conn );</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>const char *sasl_errdetail(sasl_conn_t &lt;#c.sasl_conn_t&gt; *conn);</b></dt> 
<dd><b>sasl_errdetail</b> provides more detailed information about the most recent error to occur, beyond the information contained in the SASL result code.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>conn</b> – the SASL connection context to inquire about.</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>Returns the string describing the error that occurred, or NULL if no error has occurred, or there was an error retrieving it.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i></p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
