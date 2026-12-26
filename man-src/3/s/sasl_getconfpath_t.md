---
title: "sasl_getconfpath_t(3)"
name: "sasl_getconfpath_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_getconfpath_t/"
description: "sasl_getconfpath_t – Cyrus SASL documentation"
---

<p>sasl_getconfpath_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_getconfpath_t(void *context, char ** path);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_getconfpath_t(void *context, char **path);</b></dt> 
<dd><b>sasl_getconfpath_t()</b> is used if the application wishes to use a different location for the SASL configuration files. If this callback is not used SASL will either use the location in the environment variable SASL_CONF_PATH (provided we are not SUID or SGID) or <i>/etc/sasl2</i> by default.</dd>
</dl><h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
