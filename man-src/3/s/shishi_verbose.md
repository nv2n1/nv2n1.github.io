---
title: "shishi_verbose(3)"
name: "shishi_verbose"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_verbose/"
description: "shishi_verbose – API function"
---

<p>shishi_verbose – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_verbose(Shishi * handle, const char * format, ...);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * format</dt> 
<dd>printf style format string.</dd> 
<dt>...</dt> 
<dd>printf style arguments.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prints a diagnostic message, composed from the arguments, to the output stream set in <i>handle</i>. The current verbosity setting determines whether the message is actually printed, or is suppressed due to low significance.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
