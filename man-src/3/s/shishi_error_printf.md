---
title: "shishi_error_printf(3)"
name: "shishi_error_printf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_error_printf/"
description: "shishi_error_printf – API function"
---

<p>shishi_error_printf – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_error_printf(Shishi * handle, const char * format, ...);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * format</dt> 
<dd>printf style format string.</dd> 
<dt>...</dt> 
<dd>printf style arguments.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the internal error description to a <a href="/docs/linux/man/3-printf/">printf</a>(3) formatted string. This function is mostly for Shishi's internal use, but if you develop an extension of Shishi, it may be useful to support the same infrastructure for error handling.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
