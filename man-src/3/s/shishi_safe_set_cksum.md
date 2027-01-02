---
title: "shishi_safe_set_cksum(3)"
name: "shishi_safe_set_cksum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_safe_set_cksum/"
description: "shishi_safe_set_cksum – API function"
---

<p>shishi_safe_set_cksum – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_safe_set_cksum(Shishi * handle, Shishi_asn1 safe, int32_t cksumtype, const char * cksum, size_t cksumlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 safe</dt> 
<dd>safe as allocated by <b>shishi_safe()</b>.</dd> 
<dt>int32_t cksumtype</dt> 
<dd>input checksum type to store in SAFE.</dd> 
<dt>const char * cksum</dt> 
<dd>input checksum data to store in SAFE.</dd> 
<dt>size_t cksumlen</dt> 
<dd>size of input checksum data to store in SAFE.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Store checksum value in SAFE. A checksum is usually created by calling <b>shishi_checksum()</b> on some application specific data using the key from the ticket that is being used. To save time, you may want to use <b>shishi_safe_build()</b> instead, which calculates the checksum and calls this function in one step.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
