---
title: "shishi_des_cbc_mac(3)"
name: "shishi_des_cbc_mac"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_des_cbc_mac/"
description: "shishi_des_cbc_mac – API function"
---

<p>shishi_des_cbc_mac – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_des_cbc_mac(Shishi * handle, const char key[8], const char iv[8], const char * in, size_t inlen, char * out[8]);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char key[8]</dt> 
<dd>input character array with key to use.</dd> 
<dt>const char iv[8]</dt> 
<dd>input character array with initialization vector to use, can be NULL.</dd> 
<dt>const char * in</dt> 
<dd>input character array of data to hash.</dd> 
<dt>size_t inlen</dt> 
<dd>length of input character array of data to hash.</dd> 
<dt>char * out[8]</dt> 
<dd>newly allocated character array with keyed hash of data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Computed keyed checksum of data using DES-CBC-MAC. The <i>out</i> buffer must be deallocated by the caller.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
