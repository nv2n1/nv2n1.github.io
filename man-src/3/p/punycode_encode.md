---
title: "punycode_encode(3)"
name: "punycode_encode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-punycode_encode/"
description: "punycode_encode – API function"
---

<p>punycode_encode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;punycode.h&gt;
int punycode_encode(size_t input_length, const punycode_uint [] input, const unsigned char [] case_flags, size_t * output_length, char [] output);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>size_t input_length</dt> 
<dd>The number of code points in the <i>input</i> array and the number of flags in the <i>case_flags</i> array.</dd> 
<dt>const punycode_uint [] input</dt> 
<dd>An array of code points. They are presumed to be Unicode code points, but that is not strictly REQUIRED. The array contains code points, not code units. UTF-16 uses code units D800 through DFFF to refer to code points 10000..10FFFF. The code points D800..DFFF do not occur in any valid Unicode string. The code points that can occur in Unicode strings (0..D7FF and E000..10FFFF) are also called Unicode scalar values.</dd> 
<dt>const unsigned char [] case_flags</dt> 
<dd>A <b>NULL</b> pointer or an array of boolean values parallel to the <i>input</i> array. Nonzero (true, flagged) suggests that the corresponding Unicode character be forced to uppercase after being decoded (if possible), and zero (false, unflagged) suggests that it be forced to lowercase (if possible). ASCII code points (0..7F) are encoded literally, except that ASCII letters are forced to uppercase or lowercase according to the corresponding case flags. If <i>case_flags</i> is a <b>NULL</b> pointer then ASCII letters are left as they are, and other code points are treated as unflagged.</dd> 
<dt>size_t * output_length</dt> 
<dd>The caller passes in the maximum number of ASCII code points that it can receive. On successful return it will contain the number of ASCII code points actually output.</dd> 
<dt>char [] output</dt> 
<dd>An array of ASCII code points. It is *not* null-terminated; it will contain zeros if and only if the <i>input</i> contains zeros. (Of course the caller can leave room for a terminator and add one if needed.)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a sequence of code points (presumed to be Unicode code points) to Punycode.</p>
<p>Return value: The return value can be any of the <b>Punycode_status</b> values defined above except <b>PUNYCODE_BAD_INPUT</b>. If not <b>PUNYCODE_SUCCESS</b>, then <i>output_size</i> and <i>output</i> might contain garbage.</p> <h2>DESCRIPTION</h2>
<p>Converts a sequence of code points (presumed to be Unicode code points) to Punycode.</p>
<p>Return value: The return value can be any of the <b>Punycode_status</b> values defined above except <b>PUNYCODE_BAD_INPUT</b>. If not <b>PUNYCODE_SUCCESS</b>, then <i>output_size</i> and <i>output</i> might contain garbage.</p> <h2>REPORTING BUGS</h2>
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
