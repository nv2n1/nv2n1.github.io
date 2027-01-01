---
title: "gsasl_encode(3)"
name: "gsasl_encode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_encode/"
description: "gsasl_encode – API function"
---

<p>gsasl_encode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_encode(Gsasl_session * sctx, const char * input, size_t input_len, char ** output, size_t * output_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl_session * sctx</dt> 
<dd>libgsasl session handle.</dd> 
<dt>const char * input</dt> 
<dd>input byte array.</dd> 
<dt>size_t input_len</dt> 
<dd>size of input byte array.</dd> 
<dt>char ** output</dt> 
<dd>newly allocated output byte array.</dd> 
<dt>size_t * output_len</dt> 
<dd>pointer to output variable with size of output byte array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Encode data according to negotiated SASL mechanism. This might mean that data is integrity or privacy protected.</p>
<p>The <i>output</i> buffer is allocated by this function, and it is the responsibility of caller to deallocate it by calling gsasl_free( <i>output</i> ).</p>
<p>Return value: Returns <b>GSASL_OK</b> if encoding was successful, otherwise an error code.</p> <h2>REPORTING BUGS</h2>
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
