---
title: "shishi_error_set(3)"
name: "shishi_error_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_error_set/"
description: "shishi_error_set – API function"
---

<p>shishi_error_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_error_set(Shishi * handle, const char * errstr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * errstr</dt> 
<dd>A null-terminated character string holding a description, or <b>NULL</b> to clear the internal error string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the error description to the content of <i>errstr</i>. The string is copied into the Shishi internal structure, so you can deallocate any string passed to this function.</p>
<p>This function is mostly for Shishi's internal use, but if you develop an extension of Shishi, it may be useful to support the same error handling infrastructure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
