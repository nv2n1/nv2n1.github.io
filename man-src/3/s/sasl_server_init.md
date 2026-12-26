---
title: "sasl_server_init(3)"
name: "sasl_server_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_server_init/"
description: "sasl_server_init – Cyrus SASL documentation"
---

<p>sasl_server_init – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_server_init(const sasl_callback_t *callbacks,
                     const char *appname);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_server_init(const sasl_callback_t *callbacks,</b></dt> 
 
<dt><b>const char *appname);</b></dt> 
<dd><b>sasl_server_init()</b> initializes SASL. It must be called before any calls to sasl_server_start, and only once per process. This call initializes all SASL mechanism drivers (e.g. authentication mechanisms). These are usually found in the /usr/lib/sasl2 directory but the directory may be overridden with the SASL_PATH environment variable (or at compile time).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>callbacks</b> – specifies the base callbacks for all client connections. See the <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt; man page for more information.</li> <li><b>appname</b> – is the name of the application. It is used to find the default configuration file.</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should either be handled or the authentication session should be quit.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;, <a href="/docs/linux/man/3-sasl_server_new/">sasl_server_new</a>(3) &lt;#std-saslman-sasl_server_new-3&gt;, <a href="/docs/linux/man/3-sasl_server_start/">sasl_server_start</a>(3) &lt;#std-saslman-sasl_server_start-3&gt;, <a href="/docs/linux/man/3-sasl_server_step/">sasl_server_step</a>(3) &lt;#std-saslman-sasl_server_step-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
