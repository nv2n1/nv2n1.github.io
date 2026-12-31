---
title: "tld_check_4t(3)"
name: "tld_check_4t"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tld_check_4t/"
description: "tld_check_4t – API function"
---

<p>tld_check_4t – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tld.h&gt;
int tld_check_4t(const uint32_t * in, size_t inlen, size_t * errpos, const Tld_table * tld);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint32_t * in</dt> 
<dd>Array of unicode code points to process. Does not need to be zero terminated.</dd> 
<dt>size_t inlen</dt> 
<dd>Number of unicode code points.</dd> 
<dt>size_t * errpos</dt> 
<dd>Position of offending character is returned here.</dd> 
<dt>const Tld_table * tld</dt> 
<dd>A <b>Tld_table</b> data structure representing the restrictions for which the input should be tested.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Test each of the code points in <i>in</i> for whether or not they are allowed by the data structure in <i>tld</i> , return the position of the first character for which this is not the case in <i>errpos</i> .</p>
<p>Return value: Returns the <b>Tld_rc</b> value <b>TLD_SUCCESS</b> if all code points are valid or when <i>tld</i> is null, <b>TLD_INVALID</b> if a character is not allowed, or additional error codes on general failure conditions.</p> <h2>REPORTING BUGS</h2>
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
