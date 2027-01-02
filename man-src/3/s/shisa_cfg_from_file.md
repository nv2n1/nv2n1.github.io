---
title: "shisa_cfg_from_file(3)"
name: "shisa_cfg_from_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_cfg_from_file/"
description: "shisa_cfg_from_file – API function"
---

<p>shisa_cfg_from_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_cfg_from_file(Shisa * dbh, const char * cfg);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * cfg</dt> 
<dd>File name where to read configuration.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Configures the Shisa library using a configuration file located at <i>cfg</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if successful. Typically returns <b>SHISA_CFG_NO_FILE</b> in response to a misnamed file.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
