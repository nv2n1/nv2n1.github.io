---
title: "shishi_pbkdf2_sha1(3)"
name: "shishi_pbkdf2_sha1"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_pbkdf2_sha1/"
description: "shishi_pbkdf2_sha1 – API function"
---

<p>shishi_pbkdf2_sha1 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_pbkdf2_sha1(Shishi * handle, const char * P, size_t Plen, const char * S, size_t Slen, unsigned int c, unsigned int dkLen, char * DK);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * P</dt> 
<dd>input password, an octet string</dd> 
<dt>size_t Plen</dt> 
<dd>length of password, an octet string</dd> 
<dt>const char * S</dt> 
<dd>input salt, an octet string</dd> 
<dt>size_t Slen</dt> 
<dd>length of salt, an octet string</dd> 
<dt>unsigned int c</dt> 
<dd>iteration count, a positive integer</dd> 
<dt>unsigned int dkLen</dt> 
<dd>intended length in octets of the derived key, a positive integer, at most (2^32 - 1) * hLen. The DK array must have room for this many characters.</dd> 
<dt>char * DK</dt> 
<dd>output derived key, a dkLen-octet string</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Derive key using the PBKDF2 defined in PKCS5. PBKDF2 applies a pseudorandom function to derive keys. The length of the derived key is essentially unbounded. (However, the maximum effective search space for the derived key may be limited by the structure of the underlying pseudorandom function, which is this function is always SHA1.)</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
