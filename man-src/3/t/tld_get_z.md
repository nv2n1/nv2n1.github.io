---
title: "tld_get_z(3)"
name: "tld_get_z"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tld_get_z/"
description: "tld_get_z – API function"
---

<p>tld_get_z – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tld.h&gt;
int tld_get_z(const char * in, char ** out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * in</dt> 
<dd>Zero terminated character array to process.</dd> 
<dt>char ** out</dt> 
<dd>Zero terminated ascii result string pointer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Isolate the top-level domain of <i>in</i> and return it as an ASCII string in <i>out</i> . The input string <i>in</i> may be UTF-8, ISO-8859-1 or any ASCII compatible character encoding.</p>
<p>Return value: Return <b>TLD_SUCCESS</b> on success, or the corresponding <b>Tld_rc</b> error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;help-libidn@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> GNU Libidn home page: https://www.gnu.org/software/libidn/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libidn</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libidn</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libidn</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/manual/</b></dd>
</dl>
