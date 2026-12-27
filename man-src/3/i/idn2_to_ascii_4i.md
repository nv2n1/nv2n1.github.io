---
title: "idn2_to_ascii_4i(3)"
name: "idn2_to_ascii_4i"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_to_ascii_4i/"
description: "idn2_to_ascii_4i – API function"
---

<p>idn2_to_ascii_4i – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
int idn2_to_ascii_4i(const uint32_t * input, size_t inlen, char * output, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint32_t * input</dt> 
<dd>zero terminated input Unicode (UCS-4) string.</dd> 
<dt>size_t inlen</dt> 
<dd>number of elements in <i>input</i> .</dd> 
<dt>char * output</dt> 
<dd>output zero terminated string that must have room for at least 63 characters plus the terminating zero.</dd> 
<dt>int flags</dt> 
<dd>optional <b>idn2_flags</b> to modify behaviour.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The ToASCII operation takes a sequence of Unicode code points that make up one domain label and transforms it into a sequence of code points in the ASCII range (0..7F). If ToASCII succeeds, the original sequence and the resulting sequence are equivalent labels.</p>
<p>It is important to note that the ToASCII operation can fail. ToASCII fails if any step of it fails. If any step of the ToASCII operation fails on any label in a domain name, that domain name MUST NOT be used as an internationalized domain name. The method for dealing with this failure is application-specific.</p>
<p>The inputs to ToASCII are a sequence of code points.</p>
<p>ToASCII never alters a sequence of code points that are all in the ASCII range to begin with (although it could fail). Applying the ToASCII operation multiple effect as applying it just once.</p>
<p>The default behavior of this function (when flags are zero) is to apply the IDNA2008 rules without the TR46 amendments. As the TR46 non-transitional processing is nowadays ubiquitous, when unsure, it is recommended to call this function with the <b>IDN2_NONTRANSITIONAL</b> and the <b>IDN2_NFC_INPUT</b> flags for compatibility with other software.</p> <h2>WARNING</h2>
<p>With version 2.1.1 until before version 2.3.5 this function was deprecated in favor <b>idn2_to_ascii_4i2()</b>. We still encourage you to use <b>idn2_to_ascii_4i2()</b> when appropriate.</p> <h2>RETURNS</h2>
<p>On successful conversion <b>IDN2_OK</b> is returned; if the output label would have been too long <b>IDN2_TOO_BIG_LABEL</b> is returned, or another error code is returned.</p> <h2>SINCE</h2>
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
