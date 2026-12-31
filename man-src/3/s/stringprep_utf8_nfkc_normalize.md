---
title: "stringprep_utf8_nfkc_normalize(3)"
name: "stringprep_utf8_nfkc_normalize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_utf8_nfkc_normalize/"
description: "stringprep_utf8_nfkc_normalize – API function"
---

<p>stringprep_utf8_nfkc_normalize – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
char * stringprep_utf8_nfkc_normalize(const char * str, ssize_t len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * str</dt> 
<dd>a UTF-8 encoded string.</dd> 
<dt>ssize_t len</dt> 
<dd>length of <i>str</i> , in bytes, or -1 if <i>str</i> is nul-terminated.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a string into canonical form, standardizing such issues as whether a character with an accent is represented as a base character and combining accent or as a single precomposed character.</p>
<p>The normalization mode is NFKC (ALL COMPOSE). It standardizes differences that do not affect the text content, such as the above-mentioned accent representation. It standardizes the &quot;compatibility&quot; characters in Unicode, such as SUPERSCRIPT THREE to the standard forms (in this case DIGIT THREE). Formatting information may be lost but for most text operations such characters should be considered the same. It returns a result with composed forms rather than a maximally decomposed form.</p>
<p>Return value: a newly allocated string, that is the NFKC normalized form of <i>str</i> .</p> <h2>REPORTING BUGS</h2>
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
