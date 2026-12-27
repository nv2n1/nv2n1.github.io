---
title: "idn2_to_unicode_44i(3)"
name: "idn2_to_unicode_44i"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_to_unicode_44i/"
description: "idn2_to_unicode_44i – API function"
---

<p>idn2_to_unicode_44i – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
int idn2_to_unicode_44i(const uint32_t * in, size_t inlen, uint32_t * out, size_t * outlen, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint32_t * in</dt> 
<dd>Input array with UTF-32 code points.</dd> 
<dt>size_t inlen</dt> 
<dd>number of code points of input array</dd> 
<dt>uint32_t * out</dt> 
<dd>output array with UTF-32 code points.</dd> 
<dt>size_t * outlen</dt> 
<dd>on input, maximum size of output array with UTF-32 code points, on exit, actual size of output array with UTF-32 code points.</dd> 
<dt>int flags</dt> 
<dd>Currently unused.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The ToUnicode operation takes a sequence of UTF-32 code points that make up one domain label and returns a sequence of UTF-32 code points. If the input sequence is a label in ACE form, then the result is an equivalent internationalized label that is not in ACE form, otherwise the original sequence is returned unaltered.</p>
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
