---
title: "stringprep_profile(3)"
name: "stringprep_profile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_profile/"
description: "stringprep_profile – API function"
---

<p>stringprep_profile – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
int stringprep_profile(const char * in, char ** out, const char * profile, Stringprep_profile_flags flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * in</dt> 
<dd>input array with UTF-8 string to prepare.</dd> 
<dt>char ** out</dt> 
<dd>output variable with pointer to newly allocate string.</dd> 
<dt>const char * profile</dt> 
<dd>name of stringprep profile to use.</dd> 
<dt>Stringprep_profile_flags flags</dt> 
<dd>a <b>Stringprep_profile_flags</b> value, or 0.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prepare the input zero terminated UTF-8 string according to the stringprep profile, and return the result in a newly allocated variable.</p>
<p>Note that you must convert strings entered in the systems locale into UTF-8 before using this function, see <b>stringprep_locale_to_utf8()</b>.</p>
<p>The output <i>out</i> variable must be deallocated by the caller.</p>
<p>The <i>flags</i> are one of <b>Stringprep_profile_flags</b> values, or 0.</p>
<p>The <i>profile</i> specifies the name of the stringprep profile to use. It must be one of the internally supported stringprep profiles.</p>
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
