---
title: "shishi_verify(3)"
name: "shishi_verify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_verify/"
description: "shishi_verify – API function"
---

<p>shishi_verify – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_verify(Shishi * handle, Shishi_key * key, int keyusage, int cksumtype, const char * in, size_t inlen, const char * cksum, size_t cksumlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_key * key</dt> 
<dd>key to verify checksum with.</dd> 
<dt>int keyusage</dt> 
<dd>integer specifying what this key is used for.</dd> 
<dt>int cksumtype</dt> 
<dd>the checksum algorithm to use.</dd> 
<dt>const char * in</dt> 
<dd>input array with data that was integrity protected.</dd> 
<dt>size_t inlen</dt> 
<dd>size of input array with data that was integrity protected.</dd> 
<dt>const char * cksum</dt> 
<dd>input array with alleged checksum of data.</dd> 
<dt>size_t cksumlen</dt> 
<dd>size of input array with alleged checksum of data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Verify checksum of data using key, possibly altered by supplied key usage. If key usage is 0, no key derivation is used.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
