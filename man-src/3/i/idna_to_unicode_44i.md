---

title: "idna_to_unicode_44i(3)"
name: "idna_to_unicode_44i"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idna_to_unicode_44i/"
description: "idna_to_unicode_44i – API function"
---

<p>idna_to_unicode_44i – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idna.h&gt;
int idna_to_unicode_44i(const uint32_t * in, size_t inlen, uint32_t * out, size_t * outlen, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint32_t * in</dt> 
<dd>input array with unicode code points.</dd> 
<dt>size_t inlen</dt> 
<dd>length of input array with unicode code points.</dd> 
<dt>uint32_t * out</dt> 
<dd>output array with unicode code points.</dd> 
<dt>size_t * outlen</dt> 
<dd>on input, maximum size of output array with unicode code points, on exit, actual size of output array with unicode code points.</dd> 
<dt>int flags</dt> 
<dd>an <b>Idna_flags</b> value, e.g., <b>IDNA_ALLOW_UNASSIGNED</b> or <b>IDNA_USE_STD3_ASCII_RULES</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The ToUnicode operation takes a sequence of Unicode code points that make up one domain label and returns a sequence of Unicode code points. If the input sequence is a label in ACE form, then the result is an equivalent internationalized label that is not in ACE form, otherwise the original sequence is returned unaltered.</p>
<p>ToUnicode never fails. If any step fails, then the original input sequence is returned immediately in that step.</p>
<p>The Punycode decoder can never output more code points than it inputs, but Nameprep can, and therefore ToUnicode can. Note that the number of octets needed to represent a sequence of code points depends on the particular character encoding used.</p>
<p>The inputs to ToUnicode are a sequence of code points, the AllowUnassigned flag, and the UseSTD3ASCIIRules flag. The output of ToUnicode is always a sequence of Unicode code points.</p>
<p>Return value: Returns <b>Idna_rc</b> error condition, but it must only be used for debugging purposes. The output buffer is always guaranteed to contain the correct data according to the specification (sans malloc induced errors). NB! This means that you normally ignore the return code from this function, as checking it means breaking the standard.</p> <h2>REPORTING BUGS</h2>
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
