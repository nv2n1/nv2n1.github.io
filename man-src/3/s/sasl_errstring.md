---
title: "sasl_errstring(3)"
name: "sasl_errstring"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_errstring/"
description: "sasl_errstring – Cyrus SASL documentation"
---

<p>sasl_errstring – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
const char * sasl_errstring(int saslerr,
    const char * langlist,
    const char ** outlang);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>const char * sasl_errstring(int saslerr,</b></dt> 
 
<dt><b>const char * langlist,</b></dt> 
 
<dt><b>const char ** outlang);</b></dt> 
<dd><b>sasl_errstring</b> is called to convert a SASL return code (an integer) into a human readable string. At this time the only language available is American English. Note that if the string is going to be sent to the client, a server should call sasl_usererr(3) &lt;#std-saslman-sasl_usererr-3&gt; on a return code first.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>saslerr</b> – specifies the error number to convert.</li> <li><b>langlist</b> – is currently unused; Use NULL.</li> <li><b>outlang</b> – specifies the desired <b>RFC 1766</b> &lt;https://datatracker.ietf.org/doc/html/rfc1766.html&gt; language for output. NULL defaults to “en‐us”; currently the only supported language.</li>
</ul>
<p>This function is not the recommended means of extracting error code information from SASL, instead application should use <a href="/docs/linux/man/3-sasl_errdetail/">sasl_errdetail</a>(3) &lt;#std-saslman-sasl_errdetail-3&gt;, which contains this information (and more).</p><h2>RETURN VALUE</h2>
<p>Returns the string. If langlist is NULL, US‐ASCII is used.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_errdetail/">sasl_errdetail</a>(3) &lt;#std-saslman-sasl_errdetail-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
