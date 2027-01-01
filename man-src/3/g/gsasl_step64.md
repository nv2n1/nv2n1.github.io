---
title: "gsasl_step64(3)"
name: "gsasl_step64"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_step64/"
description: "gsasl_step64 – API function"
---

<p>gsasl_step64 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_step64(Gsasl_session * sctx, const char * b64input, char ** b64output);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl_session * sctx</dt> 
<dd>libgsasl client handle.</dd> 
<dt>const char * b64input</dt> 
<dd>input base64 encoded byte array.</dd> 
<dt>char ** b64output</dt> 
<dd>newly allocated output base64 encoded byte array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is a simple wrapper around <b>gsasl_step()</b> that base64 decodes the input and base64 encodes the output.</p>
<p>The contents of the <i>b64output</i> buffer is unspecified if this functions returns anything other than <b>GSASL_OK</b> or <b>GSASL_NEEDS_MORE</b>. If this function return <b>GSASL_OK</b> or <b>GSASL_NEEDS_MORE</b>, however, the <i>b64output</i> buffer is allocated by this function, and it is the responsibility of caller to deallocate it by calling gsasl_free( <i>b64output</i> ).</p>
<p>Return value: Returns <b>GSASL_OK</b> if authenticated terminated successfully, <b>GSASL_NEEDS_MORE</b> if more data is needed, or error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gsasl@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> GNU SASL home page: https://www.gnu.org/software/gsasl/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gsasl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gsasl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gsasl</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/gsasl/manual/</b></dd>
</dl>
