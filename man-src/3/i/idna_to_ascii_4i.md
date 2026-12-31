---

title: "idna_to_ascii_4i(3)"
name: "idna_to_ascii_4i"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idna_to_ascii_4i/"
description: "idna_to_ascii_4i – API function"
---

<p>idna_to_ascii_4i – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idna.h&gt;
int idna_to_ascii_4i(const uint32_t * in, size_t inlen, char * out, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint32_t * in</dt> 
<dd>input array with unicode code points.</dd> 
<dt>size_t inlen</dt> 
<dd>length of input array with unicode code points.</dd> 
<dt>char * out</dt> 
<dd>output zero terminated string that must have room for at least 63 characters plus the terminating zero.</dd> 
<dt>int flags</dt> 
<dd>an <b>Idna_flags</b> value, e.g., <b>IDNA_ALLOW_UNASSIGNED</b> or <b>IDNA_USE_STD3_ASCII_RULES</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The ToASCII operation takes a sequence of Unicode code points that make up one domain label and transforms it into a sequence of code points in the ASCII range (0..7F). If ToASCII succeeds, the original sequence and the resulting sequence are equivalent labels.</p>
<p>It is important to note that the ToASCII operation can fail. ToASCII fails if any step of it fails. If any step of the ToASCII operation fails on any label in a domain name, that domain name MUST NOT be used as an internationalized domain name. The method for deadling with this failure is application-specific.</p>
<p>The inputs to ToASCII are a sequence of code points, the AllowUnassigned flag, and the UseSTD3ASCIIRules flag. The output of ToASCII is either a sequence of ASCII code points or a failure condition.</p>
<p>ToASCII never alters a sequence of code points that are all in the ASCII range to begin with (although it could fail). Applying the ToASCII operation multiple times has exactly the same effect as applying it just once.</p>
<p>Return value: Returns 0 on success, or an <b>Idna_rc</b> error code.</p> <h2>REPORTING BUGS</h2>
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
