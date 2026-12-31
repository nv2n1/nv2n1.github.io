---
title: "stringprep_strerror(3)"
name: "stringprep_strerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_strerror/"
description: "stringprep_strerror – API function"
---

<p>stringprep_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
const char * stringprep_strerror(Stringprep_rc rc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Stringprep_rc rc</dt> 
<dd>a <b>Stringprep_rc</b> return code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a return code integer to a text string. This string can be used to output a diagnostic message to the user.</p> <h2>STRINGPREP_OK</h2>
<p>Successful operation. This value is guaranteed to always be zero, the remaining ones are only guaranteed to hold non-zero values, for logical comparison purposes.</p> <h2>STRINGPREP_CONTAINS_UNASSIGNED</h2>
<p>String contain unassigned Unicode code points, which is forbidden by the profile.</p> <h2>STRINGPREP_CONTAINS_PROHIBITED</h2>
<p>String contain code points prohibited by the profile.</p> <h2>STRINGPREP_BIDI_BOTH_L_AND_RAL</h2>
<p>String contain code points with conflicting bidirection category.</p> <h2>STRINGPREP_BIDI_LEADTRAIL_NOT_RAL</h2>
<p>Leading and trailing character in string not of proper bidirectional category.</p> <h2>STRINGPREP_BIDI_CONTAINS_PROHIBITED</h2>
<p>Contains prohibited code points detected by bidirectional code.</p> <h2>STRINGPREP_TOO_SMALL_BUFFER</h2>
<p>Buffer handed to function was too small. This usually indicate a problem in the calling application.</p> <h2>STRINGPREP_PROFILE_ERROR</h2>
<p>The stringprep profile was inconsistent. This usually indicate an internal error in the library.</p> <h2>STRINGPREP_FLAG_ERROR</h2>
<p>The supplied flag conflicted with profile. This usually indicate a problem in the calling application.</p> <h2>STRINGPREP_UNKNOWN_PROFILE</h2>
<p>The supplied profile name was not known to the library.</p> <h2>STRINGPREP_ICONV_ERROR</h2>
<p>Character encoding conversion error.</p> <h2>STRINGPREP_NFKC_FAILED</h2>
<p>The Unicode NFKC operation failed. This usually indicate an internal error in the library.</p> <h2>STRINGPREP_MALLOC_ERROR</h2>
<p>The <b>malloc()</b> was out of memory. This is usually a fatal error.</p>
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
