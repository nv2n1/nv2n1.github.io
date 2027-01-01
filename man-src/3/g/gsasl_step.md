---
title: "gsasl_step(3)"
name: "gsasl_step"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_step/"
description: "gsasl_step – API function"
---

<p>gsasl_step – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_step(Gsasl_session * sctx, const char * input, size_t input_len, char ** output, size_t * output_len);</code></pre><h2>ARGUMENTS</h2>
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
<p>Perform one step of SASL authentication. This reads data from the other end (from <i>input</i> and <i>input_len</i> ), processes it (potentially invoking callbacks to the application), and writes data to server (into newly allocated variable <i>output</i> and <i>output_len</i> that indicate the length of <i>output</i> ).</p>
<p>The contents of the <i>output</i> buffer is unspecified if this functions returns anything other than <b>GSASL_OK</b> or <b>GSASL_NEEDS_MORE</b>. If this function return <b>GSASL_OK</b> or <b>GSASL_NEEDS_MORE</b>, however, the <br/> <i>output</i> buffer is allocated by this function, and it is the responsibility of caller to deallocate it by calling gsasl_free( <i>output</i> ).</p>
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
