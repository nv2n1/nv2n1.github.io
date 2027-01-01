---
title: "gsasl_property_set_raw(3)"
name: "gsasl_property_set_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_property_set_raw/"
description: "gsasl_property_set_raw – API function"
---

<p>gsasl_property_set_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
int gsasl_property_set_raw(Gsasl_session * sctx, Gsasl_property prop, const char * data, size_t len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl_session * sctx</dt> 
<dd>session handle.</dd> 
<dt>Gsasl_property prop</dt> 
<dd>enumerated value of Gsasl_property type, indicating the type of data in <i>data</i> .</dd> 
<dt>const char * data</dt> 
<dd>character string to store.</dd> 
<dt>size_t len</dt> 
<dd>length of character string to store.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Make a copy of <i>len</i> sized <i>data</i> and store a zero terminated version of it in the session handle for the indicated property <i>prop</i> .</p>
<p>You can immediately deallocate <i>data</i> after calling this function, without affecting the data stored in the session handle.</p>
<p>Except for the length indicator, this function is identical to gsasl_property_set.</p>
<p>Return value: <b>GSASL_OK</b> iff successful, otherwise <b>GSASL_MALLOC_ERROR</b>.</p> <h2>SINCE</h2>
<p>0.2.0</p> <h2>REPORTING BUGS</h2>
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
