---
title: "shishi_key_from_base64(3)"
name: "shishi_key_from_base64"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_key_from_base64/"
description: "shishi_key_from_base64 – API function"
---

<p>shishi_key_from_base64 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_key_from_base64(Shishi * handle, int32_t type, const char * value, Shishi_key ** key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd> 
<dt>int32_t type</dt> 
<dd>type of key.</dd> 
<dt>const char * value</dt> 
<dd>input string with base64 encoded key value, or NULL.</dd> 
<dt>Shishi_key ** key</dt> 
<dd>pointer to structure that will hold newly created key information</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a new Key information structure, and set the key type and key value. KEY contains a newly allocated structure only if this function is successful.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_INVALID_KEY if the base64 encoded key length doesn't match the key type, and SHISHI_OK on success.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
