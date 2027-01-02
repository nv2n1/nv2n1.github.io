---
title: "shishi_decrypt_ivupdate_etype(3)"
name: "shishi_decrypt_ivupdate_etype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_decrypt_ivupdate_etype/"
description: "shishi_decrypt_ivupdate_etype – API function"
---

<p>shishi_decrypt_ivupdate_etype – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_decrypt_ivupdate_etype(Shishi * handle, Shishi_key * key, int keyusage, int32_t etype, const char * iv, size_t ivlen, char ** ivout, size_t * ivoutlen, const char * in, size_t inlen, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_key * key</dt> 
<dd>key to decrypt with.</dd> 
<dt>int keyusage</dt> 
<dd>integer specifying what this key is decrypting.</dd> 
<dt>int32_t etype</dt> 
<dd>integer specifying what cipher to use.</dd> 
<dt>const char * iv</dt> 
<dd>input array with initialization vector</dd> 
<dt>size_t ivlen</dt> 
<dd>size of input array with initialization vector.</dd> 
<dt>char ** ivout</dt> 
<dd>output array with newly allocated updated initialization vector.</dd> 
<dt>size_t * ivoutlen</dt> 
<dd>size of output array with updated initialization vector.</dd> 
<dt>const char * in</dt> 
<dd>input array with data to decrypt.</dd> 
<dt>size_t inlen</dt> 
<dd>size of input array with data to decrypt.</dd> 
<dt>char ** out</dt> 
<dd>output array with newly allocated decrypted data.</dd> 
<dt>size_t * outlen</dt> 
<dd>output variable with size of newly allocated output array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decrypts data as per encryption method using specified initialization vector and key. The key actually used is derived using the key usage. If key usage is 0, no key derivation is used. The OUT buffer must be deallocated by the caller. If IVOUT or IVOUTLEN is NULL, the updated IV is not saved anywhere.</p>
<p>Note that DECRYPT(ENCRYPT(data)) does not necessarily yield data exactly. Some encryption types add pad to make the data fit into the block size of the encryption algorithm. Furthermore, the pad is not guaranteed to look in any special way, although existing implementations often pad with the zero byte. This means that you may have to &quot;frame&quot; data, so it is possible to infer the original length after decryption. Compare ASN.1 DER which contains such information.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
