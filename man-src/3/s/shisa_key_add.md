---
title: "shisa_key_add(3)"
name: "shisa_key_add"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_key_add/"
description: "shisa_key_add – API function"
---

<p>shisa_key_add – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_key_add(Shisa * dbh, const char * realm, const char * principal, const Shisa_key * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of the realm the principal belongs to.</dd> 
<dt>const char * principal</dt> 
<dd>Name of the principal to add a new key for.</dd> 
<dt>const Shisa_key * key</dt> 
<dd>Pointer to a Shisa key structure with the new key.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Adds a complete key <i>key</i> to the database entry belonging to the principal PRINCIPAL@REALM, as set by <i>principal</i> and <i>realm</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if successful, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
