---
title: "shishi_done(3)"
name: "shishi_done"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_done/"
description: "shishi_done – API function"
---

<p>shishi_done – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_done(Shishi * handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deallocates the Shishi library handle. The handle must not be used in any call to a shishi function after an execution of <b>shishi_done()</b>.</p>
<p>If there is a default <b>tkts</b>, it is written to the default tkts file. If you do not wish to write the default tkts file, close the default file before calling this function. It is closed with a simple <b>shishi_tkts_done</b>(<i>handle</i>, <b>NULL</b>). For related information, see <b>shishi_tkts_default_file_set()</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
