---
title: "shisa_enumerate_principals(3)"
name: "shisa_enumerate_principals"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_enumerate_principals/"
description: "shisa_enumerate_principals – API function"
---

<p>shisa_enumerate_principals – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_enumerate_principals(Shisa * dbh, const char * realm, char *** principals, size_t * nprincipals);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of realm, as null-terminated UTF-8 string.</dd> 
<dt>char *** principals</dt> 
<dd>Returned pointer to newly allocated array of just allocated null-terminated UTF-8 strings with principal names.</dd> 
<dt>size_t * nprincipals</dt> 
<dd>Pointer to an integer updated with the number of just allocated and returned principal names.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extracts a list of all principal names in backend belonging to the realm <i>realm</i>, as null-terminated UTF-8 strings. The caller is responsible for deallocating all strings and the array *<i>principals</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> on success, <b>SHISA_NO_REALM</b> if the specified realm does not exist, or an error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
