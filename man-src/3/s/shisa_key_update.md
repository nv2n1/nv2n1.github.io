---
title: "shisa_key_update(3)"
name: "shisa_key_update"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_key_update/"
description: "shisa_key_update – API function"
---

<p>shisa_key_update – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
int shisa_key_update(Shisa * dbh, const char * realm, const char * principal, const Shisa_key * oldkey, const Shisa_key * newkey);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>Name of the realm the principal belongs to.</dd> 
<dt>const char * principal</dt> 
<dd>Name of the principal needing an updated key.</dd> 
<dt>const Shisa_key * oldkey</dt> 
<dd>Pointer to a Shisa key structure giving matching criteria for locating the key to be updated.</dd> 
<dt>const Shisa_key * newkey</dt> 
<dd>Pointer to a complete Shisa key structure, in which all fields are used for the new key. Note that <i>oldkey</i> normally has far fewer fields filled-in.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Modifies data about a key stored in the database, a key belonging to the principal selected by <i>principal</i> and <i>realm</i>. First <i>oldkey</i> is used to locate the key to update, as does <b>shisa_keys_find()</b>. Then the found key is modified to carry whatever information is stored in <i>newkey</i>.</p>
<p>Not all elements of <i>oldkey</i> need to be filled out, only sufficiently many so as to uniquely identify the desired key. For example, if you want to modify the information stored about a unique key of etype 3, i.e., DES-CBC-MD5, then set the field <i>key</i>-&gt;etype to 3, leaving all other fields as zero.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISA_OK</b> on success, <b>SHISA_NO_KEY</b> if no key could be located, <b>SHISA_MULTIPLE_KEY_MATCH</b> if more than a single key matched the given criteria, or an error code otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
