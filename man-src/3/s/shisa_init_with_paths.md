---
title: "shisa_init_with_paths(3)"
name: "shisa_init_with_paths"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_init_with_paths/"
description: "shisa_init_with_paths – API function"
---

<p>shisa_init_with_paths – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_init_with_paths(Shisa ** dbh, const char * file);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa ** dbh</dt> 
<dd>Returned pointer to a created Shisa library handle.</dd> 
<dt>const char * file</dt> 
<dd>Filename of system configuration, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a Shisa library handle, using <b>shisa()</b>, but reading the system configuration file at the location <i>file</i>, or at the default location, should <i>file</i> be <b>NULL</b>. The path to the default system configuration file is decided at compile time ($sysconfdir/shisa.conf).</p>
<p>The handle is allocated regardless of return value, the only exception being <b>SHISA_INIT_ERROR</b>, which indicates a problem in allocating the handle. Other error conditions arise while reading a file.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b>, or an error code. The value <b>SHISA_INIT_ERROR</b> indicates a failure to create the handle.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
