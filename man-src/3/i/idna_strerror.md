---

title: "idna_strerror(3)"
name: "idna_strerror"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idna_strerror/"
description: "idna_strerror – API function"
---

<p>idna_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idna.h&gt;
const char * idna_strerror(Idna_rc rc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Idna_rc rc</dt> 
<dd>an <b>Idna_rc</b> return code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a return code integer to a text string. This string can be used to output a diagnostic message to the user.</p> <h2>IDNA_SUCCESS</h2>
<p>Successful operation. This value is guaranteed to always be zero, the remaining ones are only guaranteed to hold non-zero values, for logical comparison purposes.</p> <h2>IDNA_STRINGPREP_ERROR</h2>
<p>Error during string preparation.</p> <h2>IDNA_PUNYCODE_ERROR</h2>
<p>Error during punycode operation.</p> <h2>IDNA_CONTAINS_NON_LDH</h2>
<p>For IDNA_USE_STD3_ASCII_RULES, indicate that the string contains non-LDH ASCII characters.</p> <h2>IDNA_CONTAINS_MINUS</h2>
<p>For IDNA_USE_STD3_ASCII_RULES, indicate that the string contains a leading or trailing hyphen-minus (U+002D).</p> <h2>IDNA_INVALID_LENGTH</h2>
<p>The final output string is not within the (inclusive) range 1 to 63 characters.</p> <h2>IDNA_NO_ACE_PREFIX</h2>
<p>The string does not contain the ACE prefix (for ToUnicode).</p> <h2>IDNA_ROUNDTRIP_VERIFY_ERROR</h2>
<p>The ToASCII operation on output string does not equal the input.</p> <h2>IDNA_CONTAINS_ACE_PREFIX</h2>
<p>The input contains the ACE prefix (for ToASCII).</p> <h2>IDNA_ICONV_ERROR</h2>
<p>Character encoding conversion error.</p> <h2>IDNA_MALLOC_ERROR</h2>
<p>Could not allocate buffer (this is typically a fatal error).</p> <h2>IDNA_DLOPEN_ERROR</h2>
<p>Could not dlopen the libcidn DSO (only used internally in libc).</p>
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
