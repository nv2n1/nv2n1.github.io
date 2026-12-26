---
title: "sasl_listmech(3)"
name: "sasl_listmech"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_listmech/"
description: "sasl_listmech – Cyrus SASL documentation"
---

<p>sasl_listmech – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_listmech(sasl_conn_t *conn,
                 const char *user,
                 const char *prefix,
                 const char *sep,
                 const char *suffix,
                 const char **result,
                 unsigned *plen,
                 int *pcount);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_listmech(sasl_conn_t *conn,</b></dt> 
 
<dt><b>const char *user,</b></dt> 
 
<dt><b>const char *prefix,</b></dt> 
 
<dt><b>const char *sep,</b></dt> 
 
<dt><b>const char *suffix,</b></dt> 
 
<dt><b>const char **result,</b></dt> 
 
<dt><b>unsigned *plen,</b></dt> 
 
<dt><b>int *pcount);</b></dt> 
<dd><b>sasl_listmech</b> returns a string listing the SASL names of all the mechanisms available to the specified user. This is typically given to the client through a capability command or initial server response. Client applications need this list so that they know what mechanisms the server supports.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>conn</b> – the SASL context for this connection</li> <li><b>user</b> – (optional) restricts the mechanism list to only those available to the user.</li> <li><b>prefix</b> – appended to beginning of result</li> <li><b>sep</b> – appended between mechanisms</li> <li><b>suffix</b> – appended to end of result</li> <li><b>result</b> – NULL terminated result string (allocated/freed by library)</li> <li><b>plen</b> – length of result filled in by library. May be NULL</li> <li><b>pcount</b> – Number of mechanisms available (filled in by library). May be NULL</li>
</ul>
<h2>EXAMPLE</h2>
<pre>sasl_listmech(conn,NULL,&quot;(&quot;,&quot;,&quot;,&quot;)&quot;,&amp;mechlist,NULL,NULL);</pre>
<p>may give the following string as a result:</p> <p><i>(ANONYMOUS,KERBEROS_V4,DIGEST‐MD5)</i></p><h2>RETURN VALUE</h2>
<p>SASL functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;#std-saslman-sasl_client_new-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
