---
title: "gnutls_aead_cipher_encryptv2(3)"
name: "gnutls_aead_cipher_encryptv2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_aead_cipher_encryptv2/"
description: "gnutls_aead_cipher_encryptv2 – API function"
---

<p>gnutls_aead_cipher_encryptv2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_aead_cipher_encryptv2(gnutls_aead_cipher_hd_t handle, const void * nonce, size_t nonce_len, const giovec_t * auth_iov, int auth_iovcnt, const giovec_t * iov, int iovcnt, void * tag, size_t * tag_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_aead_cipher_hd_t handle</dt> 
<dd>is a <b>gnutls_aead_cipher_hd_t</b> type.</dd> 
<dt>const void * nonce</dt> 
<dd>the nonce to set</dd> 
<dt>size_t nonce_len</dt> 
<dd>The length of the nonce</dd> 
<dt>const giovec_t * auth_iov</dt> 
<dd>additional data to be authenticated</dd> 
<dt>int auth_iovcnt</dt> 
<dd>The number of buffers in <i>auth_iov</i></dd> 
<dt>const giovec_t * iov</dt> 
<dd>the data to be encrypted</dd> 
<dt>int iovcnt</dt> 
<dd>The number of buffers in <i>iov</i></dd> 
<dt>void * tag</dt> 
<dd>The authentication tag</dd> 
<dt>size_t * tag_size</dt> 
<dd>The size of the tag to use (use zero for the default)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is similar to <b>gnutls_aead_cipher_encrypt()</b>, but it performs in-place encryption on the provided data buffers.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.6.10</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
