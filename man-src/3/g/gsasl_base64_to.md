---
title: "gsasl_base64_to(3)"
name: "gsasl_base64_to"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_base64_to/"
description: "gsasl_base64_to – API function"
---

<p>gsasl_base64_to – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_base64_to(const char * in, size_t inlen, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * in</dt> 
<dd>input byte array.</dd> 
<dt>size_t inlen</dt> 
<dd>size of input byte array.</dd> 
<dt>char ** out</dt> 
<dd>pointer to newly allocated base64-encoded string.</dd> 
<dt>size_t * outlen</dt> 
<dd>pointer to size of newly allocated base64-encoded string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Encode data as base64. The <i>out</i> string is zero terminated, and <br/> <i>outlen</i> holds the length excluding the terminating zero. The <i>out</i> buffer must be deallocated by the caller.</p>
<p>Return value: Returns <b>GSASL_OK</b> on success, or <b>GSASL_MALLOC_ERROR</b> if input was too large or memory allocation fail.</p> <h2>SINCE</h2>
<p>0.2.2</p> <h2>REPORTING BUGS</h2>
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
