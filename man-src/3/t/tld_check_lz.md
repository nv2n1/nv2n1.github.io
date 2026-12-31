---
title: "tld_check_lz(3)"
name: "tld_check_lz"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tld_check_lz/"
description: "tld_check_lz – API function"
---

<p>tld_check_lz – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tld.h&gt;
int tld_check_lz(const char * in, size_t * errpos, const Tld_table ** overrides);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * in</dt> 
<dd>Zero-terminated string in the current locales encoding to process.</dd> 
<dt>size_t * errpos</dt> 
<dd>Position of offending character is returned here.</dd> 
<dt>const Tld_table ** overrides</dt> 
<dd>A <b>Tld_table</b> array of additional domain restriction structures that complement and supersede the built-in information.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Test each of the characters in <i>in</i> for whether or not they are allowed by the information in <i>overrides</i> or by the built-in TLD restriction data. When data for the same TLD is available both internally and in <i>overrides</i> , the information in <i>overrides</i> takes precedence. If several entries for a specific TLD are found, the first one is used. If <i>overrides</i> is <b>NULL</b>, only the built-in information is used. The position of the first offending character is returned in <i>errpos</i> . Note that the error position refers to the decoded character offset rather than the byte position in the string.</p>
<p>Return value: Returns the <b>Tld_rc</b> value <b>TLD_SUCCESS</b> if all characters are valid or when <i>tld</i> is null, <b>TLD_INVALID</b> if a character is not allowed, or additional error codes on general failure conditions.</p> <h2>REPORTING BUGS</h2>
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
