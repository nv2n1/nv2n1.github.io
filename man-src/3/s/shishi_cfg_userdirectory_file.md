---
title: "shishi_cfg_userdirectory_file(3)"
name: "shishi_cfg_userdirectory_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_cfg_userdirectory_file/"
description: "shishi_cfg_userdirectory_file – API function"
---

<p>shishi_cfg_userdirectory_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
char * shishi_cfg_userdirectory_file(Shishi * handle, const char * file);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>const char * file</dt> 
<dd>Basename of file to use for the user's configuration settings of the library.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Reports the full path to the file where the Shishi library expects to find the user's library configuration, given that the file itself is named by the parameter <i>file</i>.</p>
<p>The answer is composed from the value of <i>file</i> and the directory returned by <b>shishi_cfg_default_userdirectory()</b>. Typically, the returned string would be expanded from &quot;$HOME/.shishi/<i>file</i>&quot;.</p> <h2>RETURN VALUE</h2>
<p>Returns the absolute filename to the argument <i>file</i>, relative to the user specific Shishi configuration directory.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
