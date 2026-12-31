---
title: "stringprep_utf8_to_ucs4(3)"
name: "stringprep_utf8_to_ucs4"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_utf8_to_ucs4/"
description: "stringprep_utf8_to_ucs4 – API function"
---

<p>stringprep_utf8_to_ucs4 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
uint32_t * stringprep_utf8_to_ucs4(const char * str, ssize_t len, size_t * items_written);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * str</dt> 
<dd>a UTF-8 encoded string</dd> 
<dt>ssize_t len</dt> 
<dd>the maximum length of <i>str</i> to use. If <i>len</i> &lt; 0, then the string is nul-terminated.</dd> 
<dt>size_t * items_written</dt> 
<dd>location to store the number of characters in the result, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a string from UTF-8 to a 32-bit fixed width representation as UCS-4. The function now performs error checking to verify that the input is valid UTF-8 (before it was documented to not do error checking).</p>
<p>Return value: a pointer to a newly allocated UCS-4 string. This value must be deallocated by the caller.</p> <h2>REPORTING BUGS</h2>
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
