---
title: "shishi_generalize_ctime(3)"
name: "shishi_generalize_ctime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_generalize_ctime/"
description: "shishi_generalize_ctime – API function"
---

<p>shishi_generalize_ctime – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
time_t shishi_generalize_ctime(Shishi * handle, const char * t);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * t</dt> 
<dd>KerberosTime string to convert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a KerberosTime formatted string in <i>t</i> to integral C time representation.</p> <h2>RETURN VALUE</h2>
<p>Returns the C time corresponding to the input argument.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
