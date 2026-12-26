---
title: "sasl_verifyfile_t(3)"
name: "sasl_verifyfile_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_verifyfile_t/"
description: "sasl_verifyfile_t – Cyrus SASL documentation"
---

<p>sasl_verifyfile_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
typedef enum {
    SASL_VRFY_PLUGIN, /* a DLL/shared library plugin */
    SASL_VRFY_CONF,   /* a configuration file */
    SASL_VRFY_PASSWD, /* a password storage file */
    SASL_VRFY_OTHER   /* some other file type */
} sasl_verify_type_t
int sasl_verifyfile_t(void *context,
                const char *file,
                sasl_verify_type_t type)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_verifyfile_t(void *context,</b></dt> 
 
<dt><b>const char *file,</b></dt> 
 
<dt><b>sasl_verify_type_t type)</b></dt> 
<dd><b>sasl_verifyfile_t()</b> is used to check whether a given file is okay for use by the SASL library. This is intended to allow applications to sanity check the environment. For example, to ensure that plugins or the config file cannot be written to.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>context</b> – context from the callback record</li> <li><b>context</b> – context from the callback record</li> <li><b>file</b> – full path of the file to verify</li> <li><b>type</b> – type of the file.</li>
</ul>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should be handled.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt; <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
