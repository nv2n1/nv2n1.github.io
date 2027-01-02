---
title: "shishi_key_from_string(3)"
name: "shishi_key_from_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_key_from_string/"
description: "shishi_key_from_string – API function"
---

<p>shishi_key_from_string – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_key_from_string(Shishi * handle, int32_t type, const char * password, size_t passwordlen, const char * salt, size_t saltlen, const char * parameter, Shishi_key ** outkey);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd> 
<dt>int32_t type</dt> 
<dd>type of key.</dd> 
<dt>const char * password</dt> 
<dd>input array containing password.</dd> 
<dt>size_t passwordlen</dt> 
<dd>length of input array containing password.</dd> 
<dt>const char * salt</dt> 
<dd>input array containing salt.</dd> 
<dt>size_t saltlen</dt> 
<dd>length of input array containing salt.</dd> 
<dt>const char * parameter</dt> 
<dd>input array with opaque encryption type specific information.</dd> 
<dt>Shishi_key ** outkey</dt> 
<dd>pointer to structure that will hold newly created key information</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a new Key information structure, and set the key type and key value using <b>shishi_string_to_key()</b>. KEY contains a newly allocated structure only if this function is successful.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
