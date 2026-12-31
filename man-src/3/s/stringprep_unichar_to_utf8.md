---
title: "stringprep_unichar_to_utf8(3)"
name: "stringprep_unichar_to_utf8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_unichar_to_utf8/"
description: "stringprep_unichar_to_utf8 – API function"
---

<p>stringprep_unichar_to_utf8 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
int stringprep_unichar_to_utf8(uint32_t c, char * outbuf);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>uint32_t c</dt> 
<dd>a ISO10646 character code</dd> 
<dt>char * outbuf</dt> 
<dd>output buffer, must have at least 6 bytes of space. If <b>NULL</b>, the length will be computed and returned and nothing will be written to <i>outbuf</i> .</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a single character to UTF-8.</p>
<p>Return value: number of bytes written.</p> <h2>REPORTING BUGS</h2>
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
