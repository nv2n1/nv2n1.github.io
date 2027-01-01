---
title: "gsasl_strerror_name(3)"
name: "gsasl_strerror_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_strerror_name/"
description: "gsasl_strerror_name – API function"
---

<p>gsasl_strerror_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
const char * gsasl_strerror_name(int err);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int err</dt> 
<dd>libgsasl error code</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert return code to human readable string representing the error code symbol itself. For example, gsasl_strerror_name(<b>GSASL_OK</b>) returns the string &quot;GSASL_OK&quot;.</p>
<p>This string can be used to output a diagnostic message to the user.</p>
<p>This function is one of few in the library that can be used without a successful call to <b>gsasl_init()</b>.</p>
<p>Return value: Returns a pointer to a statically allocated string containing a string version of the error code <i>err</i> , or NULL if the error code is not known.</p> <h2>SINCE</h2>
<p>0.2.29</p> <h2>REPORTING BUGS</h2>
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
