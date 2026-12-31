---
title: "stringprep_utf8_to_locale(3)"
name: "stringprep_utf8_to_locale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_utf8_to_locale/"
description: "stringprep_utf8_to_locale – API function"
---

<p>stringprep_utf8_to_locale – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
char * stringprep_utf8_to_locale(const char * str);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * str</dt> 
<dd>input zero terminated string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert string encoded in UTF-8 into the locale's character set by using <b>stringprep_convert()</b>.</p>
<p>Return value: Returns newly allocated zero-terminated string which is <i>str</i> transcoded into the locale's character set.</p> <h2>REPORTING BUGS</h2>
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
