---
title: "pskc_check_version(3)"
name: "pskc_check_version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_check_version/"
description: "pskc_check_version – API function"
---

<p>pskc_check_version – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
const char * pskc_check_version(const char * req_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * req_version</dt> 
<dd>version string to compare with, or NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check PSKC library version.</p>
<p>See <b>PSKC_VERSION</b> for a suitable <i>req_version</i> string.</p>
<p>This function is one of few in the library that can be used without a successful call to <b>pskc_global_init()</b>.</p> <h2>RETURN VALUE</h2>
<p>Check that the version of the library is at minimum the one given as a string in <i>req_version</i> and return the actual version string of the library; return NULL if the condition is not met. If NULL is passed to this function no check is done and only the version string is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
