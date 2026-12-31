---
title: "stringprep(3)"
name: "stringprep"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep/"
description: "stringprep – API function"
---

<p>stringprep – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
int stringprep(char * in, size_t maxlen, Stringprep_profile_flags flags, const Stringprep_profile * profile);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>char * in</dt> 
<dd>input/output array with string to prepare.</dd> 
<dt>size_t maxlen</dt> 
<dd>maximum length of input/output array.</dd> 
<dt>Stringprep_profile_flags flags</dt> 
<dd>a <b>Stringprep_profile_flags</b> value, or 0.</dd> 
<dt>const Stringprep_profile * profile</dt> 
<dd>pointer to <b>Stringprep_profile</b> to use.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prepare the input zero terminated UTF-8 string according to the stringprep profile, and write back the result to the input string.</p>
<p>Note that you must convert strings entered in the systems locale into UTF-8 before using this function, see <b>stringprep_locale_to_utf8()</b>.</p>
<p>Since the stringprep operation can expand the string, <i>maxlen</i> indicate how large the buffer holding the string is. This function will not read or write to characters outside that size.</p>
<p>The <i>flags</i> are one of <b>Stringprep_profile_flags</b> values, or 0.</p>
<p>The <i>profile</i> contain the <b>Stringprep_profile</b> instructions to perform. Your application can define new profiles, possibly reusing the generic stringprep tables that always will be part of the library, or use one of the currently supported profiles.</p>
<p>Return value: Returns <b>STRINGPREP_OK</b> iff successful, or an error code.</p> <h2>REPORTING BUGS</h2>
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
