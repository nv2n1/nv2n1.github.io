---
title: "shisa_cfg_db(3)"
name: "shisa_cfg_db"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_cfg_db/"
description: "shisa_cfg_db – API function"
---

<p>shisa_cfg_db – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_cfg_db(Shisa * dbh, const char * value);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * value</dt> 
<dd>String containing database definition.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets up and opens a new database. The syntax of the parameter <i>value</i> is &quot;TYPE[ LOCATION[ PARAMETER]]&quot;, where TYPE is one of the supported database types, typically &quot;file&quot;.</p>
<p>The above substrings LOCATION and PARAMETER are optional strings passed on verbatim to the database during initialization. Neither TYPE nor LOCATION may contain embedded spaces, but PARAMETER may do so.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if a database was parsed and opened successfully.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
