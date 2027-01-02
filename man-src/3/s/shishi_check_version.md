---
title: "shishi_check_version(3)"
name: "shishi_check_version"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_check_version/"
description: "shishi_check_version – API function"
---

<p>shishi_check_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_check_version(const char * req_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * req_version</dt> 
<dd>Oldest acceptable version, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Checks that the installed library version is at least as recent as the one provided in <i>req_version</i>. The version string is formatted like &quot;1.0.2&quot;.</p>
<p>Whenever <b>NULL</b> is passed to this function, the check is suppressed, but the library version is still returned.</p> <h2>RETURN VALUE</h2>
<p>Returns the active library version, or <b>NULL</b>, should the running library be too old.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
