---
title: "oath_strerror_name(3)"
name: "oath_strerror_name"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_strerror_name/"
description: "oath_strerror_name – API function"
---

<p>oath_strerror_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
const char * oath_strerror_name(int err);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int err</dt> 
<dd>liboath error code</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert return code to human readable string representing the error code symbol itself. For example, oath_strerror_name(<b>OATH_OK</b>) returns the string &quot;OATH_OK&quot;.</p>
<p>This string can be used to output a diagnostic message to the user.</p>
<p>This function is one of few in the library that can be used without a successful call to <b>oath_init()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a statically allocated string containing a string version of the error code <i>err</i>, or NULL if the error code is not known.</p> <h2>SINCE</h2>
<p>1.8.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
