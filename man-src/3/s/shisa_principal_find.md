---
title: "shisa_principal_find(3)"
name: "shisa_principal_find"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_principal_find/"
description: "shisa_principal_find – API function"
---

<p>shisa_principal_find – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_principal_find(Shisa * dbh, const char * realm, const char * principal, Shisa_principal * ph);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of the realm the principal belongs to.</dd> 
<dt>const char * principal</dt> 
<dd>Name of principal to get information about.</dd> 
<dt>Shisa_principal * ph</dt> 
<dd>Pointer to a previously allocated principal structure where information about the principal is to be stored.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extracts information about given the PRINCIPAL@REALM pair selected by <i>principal</i> and <i>realm</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if successful, <b>SHISA_NO_REALM</b> if the indicated realm does not exist, <b>SHISA_NO_PRINCIPAL</b> if the indicated principal does not exist, or an error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
