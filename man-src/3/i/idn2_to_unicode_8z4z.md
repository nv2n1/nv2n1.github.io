---
title: "idn2_to_unicode_8z4z(3)"
name: "idn2_to_unicode_8z4z"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_to_unicode_8z4z/"
description: "idn2_to_unicode_8z4z – API function"
---

<p>idn2_to_unicode_8z4z – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
int idn2_to_unicode_8z4z(const char * input, uint32_t ** output, G_GNUC_UNUSED int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * input</dt> 
<dd>Input zero-terminated UTF-8 string.</dd> 
<dt>uint32_t ** output</dt> 
<dd>Newly allocated UTF-32/UCS-4 output string.</dd> 
<dt>G_GNUC_UNUSED int flags</dt> 
<dd>Currently unused.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a possibly ACE encoded domain name in UTF-8 format into a UTF-32 string (punycode decoding). The output buffer will be zero-terminated and must be deallocated by the caller.</p>
<p> <br/> <i>output</i> may be NULL to test lookup of <i>input</i> without allocating memory.</p> <h2>SINCE</h2>
<p>2.0.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;help-libidn@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> Libidn2 home page: https://www.gnu.org/software/libidn2/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2025 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libidn2</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libidn2</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libidn2</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/libidn2/manual/</b></dd>
</dl>
