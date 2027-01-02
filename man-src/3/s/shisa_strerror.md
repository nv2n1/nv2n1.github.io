---
title: "shisa_strerror(3)"
name: "shisa_strerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_strerror/"
description: "shisa_strerror – API function"
---

<p>shisa_strerror – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
const char * shisa_strerror(int err);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int err</dt> 
<dd>Shisa error code.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Explains verbally an error status <i>err</i>. The returned string can be used to compose a diagnostic message of benefit to a user.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a statically allocated string, containing a description of the error given as input argument.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
