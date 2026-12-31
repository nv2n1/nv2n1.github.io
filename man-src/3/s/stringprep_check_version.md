---
title: "stringprep_check_version(3)"
name: "stringprep_check_version"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringprep_check_version/"
description: "stringprep_check_version – API function"
---

<p>stringprep_check_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringprep.h&gt;
const char * stringprep_check_version(const char * req_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * req_version</dt> 
<dd>Required version number, or NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check that the version of the library is at minimum the requested one and return the version string; return NULL if the condition is not satisfied. If a NULL is passed to this function, no check is done, but the version string is simply returned.</p>
<p>See <b>STRINGPREP_VERSION</b> for a suitable <i>req_version</i> string.</p>
<p>Return value: Version string of run-time library, or NULL if the run-time library does not meet the required version number.</p> <h2>REPORTING BUGS</h2>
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
