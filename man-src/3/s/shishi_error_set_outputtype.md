---
title: "shishi_error_set_outputtype(3)"
name: "shishi_error_set_outputtype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_error_set_outputtype/"
description: "shishi_error_set_outputtype – API function"
---

<p>shishi_error_set_outputtype – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_error_set_outputtype(Shishi * handle, int type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>int type</dt> 
<dd>output type, of enum type <b>Shishi_outputtype</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the output type (<b>NULL</b>, <b>stderr</b> or <b>syslog</b>) used for information and warning messages. Intended values are <b>SHISHI_OUTPUTTYPE_NULL</b>, for no output at all, <b>SHISHI_OUTPUTTYPE_STDERR</b> for output to the console, and <b>SHISHI_OUTPUTTYPE_SYSLOG</b> for syslog messaging. The first value covers everything different from the latter two values.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
