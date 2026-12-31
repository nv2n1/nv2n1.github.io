---
title: "stringprep_ucs4_to_utf8(3)"
name: "stringprep_ucs4_to_utf8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_ucs4_to_utf8/"
description: "stringprep_ucs4_to_utf8 – API function"
---

<p>stringprep_ucs4_to_utf8 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
char * stringprep_ucs4_to_utf8(const uint32_t * str, ssize_t len, size_t * items_read, size_t * items_written);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint32_t * str</dt> 
<dd>a UCS-4 encoded string</dd> 
<dt>ssize_t len</dt> 
<dd>the maximum length of <i>str</i> to use. If <i>len</i> &lt; 0, then the string is terminated with a 0 character.</dd> 
<dt>size_t * items_read</dt> 
<dd>location to store number of characters read read, or <b>NULL</b>.</dd> 
<dt>size_t * items_written</dt> 
<dd>location to store number of bytes written or <b>NULL</b>. The value here stored does not include the trailing 0 byte.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a string from a 32-bit fixed width representation as UCS-4. to UTF-8. The result will be terminated with a 0 byte.</p>
<p>Return value: a pointer to a newly allocated UTF-8 string. This value must be deallocated by the caller. If an error occurs, <b>NULL</b> will be returned.</p> <h2>REPORTING BUGS</h2>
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
