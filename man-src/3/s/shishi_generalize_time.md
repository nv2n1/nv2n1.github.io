---
title: "shishi_generalize_time(3)"
name: "shishi_generalize_time"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_generalize_time/"
description: "shishi_generalize_time – API function"
---

<p>shishi_generalize_time – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_generalize_time(Shishi * handle, time_t t);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>time_t t</dt> 
<dd>C time to convert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts C time <i>t</i> to a KerberosTime string representation. The returned string must not be deallocated by the caller.</p> <h2>RETURN VALUE</h2>
<p>Returns a KerberosTime formatted string corresponding to the input parameter.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
