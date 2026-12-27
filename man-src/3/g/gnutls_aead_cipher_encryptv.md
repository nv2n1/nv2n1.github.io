---
title: "gnutls_aead_cipher_encryptv(3)"
name: "gnutls_aead_cipher_encryptv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_aead_cipher_encryptv/"
description: "gnutls_aead_cipher_encryptv – API function"
---

<p>gnutls_aead_cipher_encryptv – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_aead_cipher_encryptv(gnutls_aead_cipher_hd_t handle, const void * nonce, size_t nonce_len, const giovec_t * auth_iov, int auth_iovcnt, size_t tag_size, const giovec_t * iov, int iovcnt, void * ctext, size_t * ctext_len);</code></pre><h2>ARGUMENTS</h2>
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
<dt>size_t tag_size</dt> 
<dd>The size of the tag to use (use zero for the default)</dd> 
<dt>const giovec_t * iov</dt> 
<dd>the data to be encrypted</dd> 
<dt>int iovcnt</dt> 
<dd>The number of buffers in <i>iov</i></dd> 
<dt>void * ctext</dt> 
<dd>the encrypted data including authentication tag</dd> 
<dt>size_t * ctext_len</dt> 
<dd>the length of encrypted data (initially must hold the maximum available size, including space for tag)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will encrypt the provided data buffers using the algorithm specified by the context. The output data will contain the authentication tag.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
