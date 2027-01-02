---
title: "shisa_principal_add(3)"
name: "shisa_principal_add"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_principal_add/"
description: "shisa_principal_add – API function"
---

<p>shisa_principal_add – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_principal_add(Shisa * dbh, const char * realm, const char * principal, const Shisa_principal * ph, const Shisa_key * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of the realm the principal belongs to.</dd> 
<dt>const char * principal</dt> 
<dd>Name of principal to add. When set to <b>NULL</b>, only the realm <i>realm</i> is created.</dd> 
<dt>const Shisa_principal * ph</dt> 
<dd>Pointer to a principal structure with information to store in the database.</dd> 
<dt>const Shisa_key * key</dt> 
<dd>Pointer to a key structure with information to store in the database.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Inserts the given information into the database for the principal PRINCIPAL@REALM. In case <i>principal</i> is <b>NULL</b>, the parameters <i>ph</i> and <i>key</i> are not used, so only the realm is added to the database.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if the information was successfully added, or an error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
