---
title: "shisa_key_remove(3)"
name: "shisa_key_remove"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_key_remove/"
description: "shisa_key_remove – API function"
---

<p>shisa_key_remove – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_key_remove(Shisa * dbh, const char * realm, const char * principal, const Shisa_key * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of the realm the principal belongs to.</dd> 
<dt>const char * principal</dt> 
<dd>Name of the principal whose key is to be removed.</dd> 
<dt>const Shisa_key * key</dt> 
<dd>Pointer to a Shisa key structure with hints on matching criteria for the key to select.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Removes from the Shisa database a key, matching the hints in <i>key</i>, for the user PRINCIPAL@REALM. Not all elements of <i>key</i> need to be filled in, only those relevant to locate the key uniquely.</p>
<p>For example, if you want to remove the only key of etype 3, i.e., DES-CBC-MD5, then set the field <i>key</i>-&gt;etype to 3, and all other fields to zero.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> on success, <b>SHISA_NO_KEY</b> if no key could be located, <b>SHISA_MULTIPLE_KEY_MATCH</b> if more than one key matched the given criteria, or an error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
