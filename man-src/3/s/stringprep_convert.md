---
title: "stringprep_convert(3)"
name: "stringprep_convert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_convert/"
description: "stringprep_convert – API function"
---

<p>stringprep_convert – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
char * stringprep_convert(const char * str, const char * to_codeset, const char * from_codeset);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * str</dt> 
<dd>input zero-terminated string.</dd> 
<dt>const char * to_codeset</dt> 
<dd>name of destination character set.</dd> 
<dt>const char * from_codeset</dt> 
<dd>name of origin character set, as used by <i>str</i> .</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert the string from one character set to another using the system's <b>iconv()</b> function.</p>
<p>Return value: Returns newly allocated zero-terminated string which is <i>str</i> transcoded into to_codeset.</p> <h2>REPORTING BUGS</h2>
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
