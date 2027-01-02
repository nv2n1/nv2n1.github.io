---
title: "shisa_init(3)"
name: "shisa_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_init/"
description: "shisa_init – API function"
---

<p>shisa_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_init(Shisa ** dbh);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa ** dbh</dt> 
<dd>Returned pointer to a created Shisa library handle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a Shisa library handle, using <b>shisa()</b>, reading the system configuration file from its default location. The path to the default system configuration file is decided at compile time ($sysconfdir/shisa.conf).</p>
<p>The handle is allocated regardless of return value, the only exception being <b>SHISA_INIT_ERROR</b>, which indicates a problem in allocating the handle. Other error conditions arise while reading a file.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b>, or an error code. The value <b>SHISA_INIT_ERROR</b> indicates a failure to create the handle.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
