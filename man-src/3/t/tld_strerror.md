---
title: "tld_strerror(3)"
name: "tld_strerror"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tld_strerror/"
description: "tld_strerror – API function"
---

<p>tld_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tld.h&gt;
const char * tld_strerror(Tld_rc rc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tld_rc rc</dt> 
<dd>tld return code</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a return code integer to a text string. This string can be used to output a diagnostic message to the user.</p> <h2>TLD_SUCCESS</h2>
<p>Successful operation. This value is guaranteed to always be zero, the remaining ones are only guaranteed to hold non-zero values, for logical comparison purposes.</p> <h2>TLD_INVALID</h2>
<p>Invalid character found.</p> <h2>TLD_NODATA</h2>
<p>No input data was provided.</p> <h2>TLD_MALLOC_ERROR</h2>
<p>Error during memory allocation.</p> <h2>TLD_ICONV_ERROR</h2>
<p>Character encoding conversion error.</p> <h2>TLD_NO_TLD</h2>
<p>No top-level domain found in domain string.</p>
<p>Return value: Returns a pointer to a statically allocated string containing a description of the error with the return code <i>rc</i> .</p> <h2>REPORTING BUGS</h2>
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
