---
title: "gsasl_free(3)"
name: "gsasl_free"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_free/"
description: "gsasl_free – API function"
---

<p>gsasl_free – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
void gsasl_free(void * ptr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>void * ptr</dt> 
<dd>memory pointer</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Invoke free( <i>ptr</i> ) to de-allocate memory pointer. Typically used on strings allocated by other libgsasl functions.</p>
<p>This is useful on Windows where libgsasl is linked to one CRT and the application is linked to another CRT. Then malloc/free will not use the same heap. This happens if you build libgsasl using mingw32 and the application with Visual Studio.</p> <h2>SINCE</h2>
<p>0.2.19</p> <h2>REPORTING BUGS</h2>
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
