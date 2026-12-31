---
title: "stringprep_utf8_to_unichar(3)"
name: "stringprep_utf8_to_unichar"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_utf8_to_unichar/"
description: "stringprep_utf8_to_unichar – API function"
---

<p>stringprep_utf8_to_unichar – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
uint32_t stringprep_utf8_to_unichar(const char * p);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * p</dt> 
<dd>a pointer to Unicode character encoded as UTF-8</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a sequence of bytes encoded as UTF-8 to a Unicode character. If <i>p</i> does not point to a valid UTF-8 encoded character, results are undefined.</p>
<p>Return value: the resulting character.</p> <h2>DESCRIPTION</h2>
<p>Converts a sequence of bytes encoded as UTF-8 to a Unicode character. If <i>p</i> does not point to a valid UTF-8 encoded character, results are undefined.</p>
<p>Return value: the resulting character.</p> <h2>REPORTING BUGS</h2>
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
