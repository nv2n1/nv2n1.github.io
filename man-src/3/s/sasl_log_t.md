---
title: "sasl_log_t(3)"
name: "sasl_log_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_log_t/"
description: "sasl_log_t – Cyrus SASL documentation"
---

<p>sasl_log_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_log_t(void *context,
              int level,
              const char * message);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_log_t(void *context,</b></dt> 
 
<dt><b>int level,</b></dt> 
 
<dt><b>const char * message);</b></dt> 

</dl> <dl> 
<dt><b>sasl_log_t</b> is used to log warning/error messages from the</dt> 
<dd>SASL library. If not specified <b>syslog</b> will be used.</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
