---
title: "shishi_arcfour(3)"
name: "shishi_arcfour"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_arcfour/"
description: "shishi_arcfour – API function"
---

<p>shishi_arcfour – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_arcfour(Shishi * handle, int decryptp, const char * key, size_t keylen, const char iv[258], char * ivout[258], const char * in, size_t inlen, char ** out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>int decryptp</dt> 
<dd>0 to indicate encryption, non-0 to indicate decryption.</dd> 
<dt>const char * key</dt> 
<dd>input character array with key to use.</dd> 
<dt>size_t keylen</dt> 
<dd>length of input key array.</dd> 
<dt>const char iv[258]</dt> 
<dd>input character array with initialization vector to use, or NULL.</dd> 
<dt>char * ivout[258]</dt> 
<dd>output character array with updated initialization vector, or NULL.</dd> 
<dt>const char * in</dt> 
<dd>input character array of data to encrypt/decrypt.</dd> 
<dt>size_t inlen</dt> 
<dd>length of input character array of data to encrypt/decrypt.</dd> 
<dt>char ** out</dt> 
<dd>newly allocated character array with encrypted/decrypted data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Encrypt or decrypt data (depending on <i>decryptp</i>) using ARCFOUR. The <i>out</i> buffer must be deallocated by the caller.</p>
<p>The &quot;initialization vector&quot; used here is the concatenation of the sbox and i and j, and is thus always of size 256 + 1 + 1. This is a slight abuse of terminology, and assumes you know what you are doing. Don't use it if you can avoid to.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
