---
title: "gss_check_version(3)"
name: "gss_check_version"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gss_check_version/"
description: "gss_check_version – API function"
---

<p>gss_check_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gss.h&gt;
const char * gss_check_version(const char * req_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * req_version</dt> 
<dd>version string to compare with, or NULL</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check that the version of the library is at minimum the one given as a string in <i>req_version</i>.</p> <h2>WARNING</h2>
<p>This function is a GNU GSS specific extension, and is not part of the official GSS API.</p> <h2>RETURN VALUE</h2>
<p>The actual version string of the library; NULL if the <br/> condition is not met. If NULL is passed to this function no <br/> check is done and only the version string is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gss@gnu.org&gt;. GNU Generic Security Service home page: http://www.gnu.org/software/gss/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gss</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gss</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gss</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
