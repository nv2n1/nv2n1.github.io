---
title: "shishi_strerror(3)"
name: "shishi_strerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_strerror/"
description: "shishi_strerror – API function"
---

<p>shishi_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_strerror(int err);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int err</dt> 
<dd>shishi error code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts the return code in <i>err</i> to a human readable string.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a statically allocated string containing a description of the error with code <i>err</i>. This string can be used to output a diagnostic message to the user.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
