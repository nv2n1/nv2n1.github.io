---
title: "sasl_getopt_t(3)"
name: "sasl_getopt_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_getopt_t/"
description: "sasl_getopt_t – Cyrus SASL documentation"
---

<p>sasl_getopt_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_getopt_t(void *context,
               const char *plugin_name,
               const char *option,
               const char ** result,
               unsigned * len);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_getopt_t(void *context,</b></dt> 
 
<dt><b>const char *plugin_name,</b></dt> 
 
<dt><b>const char *option,</b></dt> 
 
<dt><b>const char ** result,</b></dt> 
 
<dt><b>unsigned * len);</b></dt> 
<dd><b>sasl_getopt_t</b> is used to retrieve an option, often mechanism specific, from the application. An example of this is requesting what KERBEROS_V4 srvtab file to use.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>context</b> – is the SASL connection context</li> <li><b>plugin_name</b> – is the plugin this value is for.</li> <li><b>option</b> – is a string representing the option. A common option that all server applications should handle is the method for checking plaintext passwords. See the administrators guide &lt;https://www.cyrusimap.org/sasl/sasl/sysadmin.html&gt; for a full description of this option.</li>
</ul>
<p>Memory management of options supplied by the getopt callback should be done by the application, however, any requested option must remain available until the callback is no longer valid. That is, when <a href="/docs/linux/man/3-sasl_dispose/">sasl_dispose</a>(3) &lt;#std-saslman-sasl_dispose-3&gt; is called for a the connection it is associated with, or <a href="/docs/linux/man/3-sasl_done/">sasl_done</a>(3) &lt;#std-saslman-sasl_done-3&gt; is called for global callbacks.</p><h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
