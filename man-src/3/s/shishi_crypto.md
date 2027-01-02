---
title: "shishi_crypto(3)"
name: "shishi_crypto"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_crypto/"
description: "shishi_crypto – API function"
---

<p>shishi_crypto – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_crypto * shishi_crypto(Shishi * handle, Shishi_key * key, int keyusage, int32_t etype, const char * iv, size_t ivlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_key * key</dt> 
<dd>key to encrypt with.</dd> 
<dt>int keyusage</dt> 
<dd>integer specifying what this key will encrypt/decrypt.</dd> 
<dt>int32_t etype</dt> 
<dd>integer specifying what cipher to use.</dd> 
<dt>const char * iv</dt> 
<dd>input array with initialization vector</dd> 
<dt>size_t ivlen</dt> 
<dd>size of input array with initialization vector.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Initialize a crypto context. This store a key, keyusage, encryption type and initialization vector in a &quot;context&quot;, and the caller can then use this context to perform encryption via <b>shishi_crypto_encrypt()</b> and decryption via <b>shishi_crypto_encrypt()</b> without supplying all those details again. The functions also takes care of propagating the IV between calls.</p>
<p>When the application no longer need to use the context, it should deallocate resources associated with it by calling <b>shishi_crypto_close()</b>.</p> <h2>RETURN VALUE</h2>
<p>Return a newly allocated crypto context.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
