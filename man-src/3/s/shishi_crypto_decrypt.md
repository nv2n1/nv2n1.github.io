---
title: "shishi_crypto_decrypt(3)"
name: "shishi_crypto_decrypt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_crypto_decrypt/"
description: "shishi_crypto_decrypt – API function"
---

<p>shishi_crypto_decrypt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_crypto_decrypt(Shishi_crypto * ctx, const char * in, size_t inlen, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_crypto * ctx</dt> 
<dd>crypto context as returned by <b>shishi_crypto()</b>.</dd> 
<dt>const char * in</dt> 
<dd>input array with data to decrypt.</dd> 
<dt>size_t inlen</dt> 
<dd>size of input array with data to decrypt.</dd> 
<dt>char ** out</dt> 
<dd>output array with newly allocated decrypted data.</dd> 
<dt>size_t * outlen</dt> 
<dd>output variable with size of newly allocated output array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decrypt data, using information (e.g., key and initialization vector) from context. The IV is updated inside the context after this call.</p>
<p>When the application no longer need to use the context, it should deallocate resources associated with it by calling <b>shishi_crypto_close()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
