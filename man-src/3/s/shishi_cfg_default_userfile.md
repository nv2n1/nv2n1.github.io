---
title: "shishi_cfg_default_userfile(3)"
name: "shishi_cfg_default_userfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_cfg_default_userfile/"
description: "shishi_cfg_default_userfile – API function"
---

<p>shishi_cfg_default_userfile – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_cfg_default_userfile(Shishi * handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Reports the absolute filename of the default user configuration file. This is typically &quot;$HOME/.shishi/shishi.conf&quot;.</p>
<p>The value of $SHISHI_HOME will change the directory part, as stated regarding <b>shishi_cfg_default_userdirectory()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns the user's configuration filename.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
