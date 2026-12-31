---
title: "stringprep_4i(3)"
name: "stringprep_4i"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_4i/"
description: "stringprep_4i – API function"
---

<p>stringprep_4i – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
int stringprep_4i(uint32_t * ucs4, size_t * len, size_t maxucs4len, Stringprep_profile_flags flags, const Stringprep_profile * profile);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>uint32_t * ucs4</dt> 
<dd>input/output array with string to prepare.</dd> 
<dt>size_t * len</dt> 
<dd>on input, length of input array with Unicode code points, on exit, length of output array with Unicode code points.</dd> 
<dt>size_t maxucs4len</dt> 
<dd>maximum length of input/output array.</dd> 
<dt>Stringprep_profile_flags flags</dt> 
<dd>a <b>Stringprep_profile_flags</b> value, or 0.</dd> 
<dt>const Stringprep_profile * profile</dt> 
<dd>pointer to <b>Stringprep_profile</b> to use.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prepare the input UCS-4 string according to the stringprep profile, and write back the result to the input string.</p>
<p>The input is not required to be zero terminated ( <i>ucs4</i> [ <i>len</i> ] = 0). The output will not be zero terminated unless <i>ucs4</i> [ <i>len</i> ] = 0. Instead, see <b>stringprep_4zi()</b> if your input is zero terminated or if you want the output to be.</p>
<p>Since the stringprep operation can expand the string, <i>maxucs4len</i> indicate how large the buffer holding the string is. This function will not read or write to code points outside that size.</p>
<p>The <i>flags</i> are one of <b>Stringprep_profile_flags</b> values, or 0.</p>
<p>The <i>profile</i> contain the <b>Stringprep_profile</b> instructions to perform. Your application can define new profiles, possibly reusing the generic stringprep tables that always will be part of the library, or use one of the currently supported profiles.</p>
<p>Return value: Returns <b>STRINGPREP_OK</b> iff successful, or an <b>Stringprep_rc</b> error code.</p> <h2>DESCRIPTION</h2>
<p>Prepare the input UCS-4 string according to the stringprep profile, and write back the result to the input string.</p>
<p>The input is not required to be zero terminated ( <i>ucs4</i> [ <i>len</i> ] = 0). The output will not be zero terminated unless <i>ucs4</i> [ <i>len</i> ] = 0. Instead, see <b>stringprep_4zi()</b> if your input is zero terminated or if you want the output to be.</p>
<p>Since the stringprep operation can expand the string, <i>maxucs4len</i> indicate how large the buffer holding the string is. This function will not read or write to code points outside that size.</p>
<p>The <i>flags</i> are one of <b>Stringprep_profile_flags</b> values, or 0.</p>
<p>The <i>profile</i> contain the <b>Stringprep_profile</b> instructions to perform. Your application can define new profiles, possibly reusing the generic stringprep tables that always will be part of the library, or use one of the currently supported profiles.</p>
<p>Return value: Returns <b>STRINGPREP_OK</b> iff successful, or an <b>Stringprep_rc</b> error code.</p> <h2>REPORTING BUGS</h2>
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
