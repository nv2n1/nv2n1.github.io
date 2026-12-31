---
title: "punycode_decode(3)"
name: "punycode_decode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-punycode_decode/"
description: "punycode_decode – API function"
---

<p>punycode_decode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;punycode.h&gt;
int punycode_decode(size_t input_length, const char [] input, size_t * output_length, punycode_uint [] output, unsigned char [] case_flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>size_t input_length</dt> 
<dd>The number of ASCII code points in the <i>input</i> array.</dd> 
<dt>const char [] input</dt> 
<dd>An array of ASCII code points (0..7F).</dd> 
<dt>size_t * output_length</dt> 
<dd>The caller passes in the maximum number of code points that it can receive into the <i>output</i> array (which is also the maximum number of flags that it can receive into the <br/> <i>case_flags</i> array, if <i>case_flags</i> is not a <b>NULL</b> pointer). On successful return it will contain the number of code points actually output (which is also the number of flags actually output, if case_flags is not a null pointer). The decoder will never need to output more code points than the number of ASCII code points in the input, because of the way the encoding is defined. The number of code points output cannot exceed the maximum possible value of a punycode_uint, even if the supplied <br/> <i>output_length</i> is greater than that.</dd> 
<dt>punycode_uint [] output</dt> 
<dd>An array of code points like the input argument of <b>punycode_encode()</b> (see above).</dd> 
<dt>unsigned char [] case_flags</dt> 
<dd>A <b>NULL</b> pointer (if the flags are not needed by the caller) or an array of boolean values parallel to the <i>output</i> array. Nonzero (true, flagged) suggests that the corresponding Unicode character be forced to uppercase by the caller (if possible), and zero (false, unflagged) suggests that it be forced to lowercase (if possible). ASCII code points (0..7F) are output already in the proper case, but their flags will be set appropriately so that applying the flags would be harmless.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts Punycode to a sequence of code points (presumed to be Unicode code points).</p>
<p>Return value: The return value can be any of the <b>Punycode_status</b> values defined above. If not <b>PUNYCODE_SUCCESS</b>, then <br/> <i>output_length</i> , <i>output</i> , and <i>case_flags</i> might contain garbage.</p> <h2>REPORTING BUGS</h2>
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
