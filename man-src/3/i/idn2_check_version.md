---
title: "idn2_check_version(3)"
name: "idn2_check_version"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_check_version/"
description: "idn2_check_version – API function"
---

<p>idn2_check_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
const char * idn2_check_version(const char * req_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * req_version</dt> 
<dd>version string to compare with, or NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check IDN2 library version. This function can also be used to read out the version of the library code used. See <b>IDN2_VERSION</b> for a suitable <i>req_version</i> string, it corresponds to the idn2.h header file version. Normally these two version numbers match, but if you are using an application built against an older libidn2 with a newer libidn2 shared library they will be different.</p>
<p>Return value: Check that the version of the library is at minimum the one given as a string in <i>req_version</i> and return the actual version string of the library; return NULL if the condition is not met. If NULL is passed to this function no check is done and only the version string is returned.</p> <h2>REPORTING BUGS</h2>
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
