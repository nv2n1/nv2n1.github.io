---
title: "shisa_principal_remove(3)"
name: "shisa_principal_remove"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_principal_remove/"
description: "shisa_principal_remove – API function"
---

<p>shisa_principal_remove – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_principal_remove(Shisa * dbh, const char * realm, const char * principal);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of the realm the principal belongs to.</dd> 
<dt>const char * principal</dt> 
<dd>Name of the principal to remove. Set to <b>NULL</b>, only the realm <i>realm</i> is removed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Removes all information stored in the database for the given principal PRINCIPAL@REALM. When <i>principal</i> is <b>NULL</b>, then the realm <i>realm</i> is itself removed, but this can only succeed if the realm is already empty of principals.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if successful, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
