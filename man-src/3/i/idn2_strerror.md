---
title: "idn2_strerror(3)"
name: "idn2_strerror"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_strerror/"
description: "idn2_strerror – API function"
---

<p>idn2_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
const char * idn2_strerror(int rc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int rc</dt> 
<dd>return code from another libidn2 function.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert internal libidn2 error code to a humanly readable string. The returned pointer must not be de-allocated by the caller.</p>
<p>Return value: A humanly readable string describing error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;help-libidn@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> Libidn2 home page: https://www.gnu.org/software/libidn2/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2025 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libidn2</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libidn2</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libidn2</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/libidn2/manual/</b></dd>
</dl>
