---
title: "shishi_error_clear(3)"
name: "shishi_error_clear"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_error_clear/"
description: "shishi_error_clear – API function"
---

<p>shishi_error_clear – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_error_clear(Shishi * handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Clears the internal error description. See <b>shishi_error()</b> on how to access the error string, and <b>shishi_error_set()</b> as well as <b>shishi_error_printf()</b> on how to set the error string.</p>
<p>This function is mostly for Shishi's internal use, but if you develop an extension of Shishi, it may be useful to support the same error handling infrastructure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
