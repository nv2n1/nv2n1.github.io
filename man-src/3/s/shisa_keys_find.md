---
title: "shisa_keys_find(3)"
name: "shisa_keys_find"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_keys_find/"
description: "shisa_keys_find – API function"
---

<p>shisa_keys_find – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_keys_find(Shisa * dbh, const char * realm, const char * principal, const Shisa_key * hint, Shisa_key *** keys, size_t * nkeys);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of the realm the principal belongs to.</dd> 
<dt>const char * principal</dt> 
<dd>Name of the principal whose keys are examined.</dd> 
<dt>const Shisa_key * hint</dt> 
<dd>Pointer to a Shisa key structure with hints on matching criteria for relevant keys. <b>NULL</b> matches all keys.</dd> 
<dt>Shisa_key *** keys</dt> 
<dd>Returned pointer to a newly allocated array of Shisa key structures.</dd> 
<dt>size_t * nkeys</dt> 
<dd>Pointer to an integer updated with the number of allocated Shisa key structures in *<i>keys</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Iterates through the set of keys belonging to PRINCIPAL@REALM, as selected by <i>principal</i> and <i>realm</i>. Then extracts any keys that match the criteria in <i>hint</i>.</p>
<p>Not all elements of <i>hint</i> need to be filled in. Set only the fields you are interested in. For example, if you want to extract all keys of etype 3, i.e., DES-CBC-MD5, then set the field <i>key</i>-&gt;etype to 3, and all other fields to zero.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> if successful, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
