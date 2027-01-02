---
title: "shisa_enumerate_realms(3)"
name: "shisa_enumerate_realms"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_enumerate_realms/"
description: "shisa_enumerate_realms – API function"
---

<p>shisa_enumerate_realms – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_enumerate_realms(Shisa * dbh, char *** realms, size_t * nrealms);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>char *** realms</dt> 
<dd>Returned pointer to a newly allocated array of also allocated and null-terminated UTF-8 strings with realm names.</dd> 
<dt>size_t * nrealms</dt> 
<dd>Pointer to a number which is updated with the number of just allocated and returned realm strings.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extracts a list of all realm names in backend, as null-terminated UTF-8 strings. The caller is responsible for deallocating all strings as well as the array *<i>realms</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
