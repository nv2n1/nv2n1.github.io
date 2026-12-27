---
title: "gnutls_aead_cipher_decrypt(3)"
name: "gnutls_aead_cipher_decrypt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_aead_cipher_decrypt/"
description: "gnutls_aead_cipher_decrypt – API function"
---

<p>gnutls_aead_cipher_decrypt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_aead_cipher_decrypt(gnutls_aead_cipher_hd_t handle, const void * nonce, size_t nonce_len, const void * auth, size_t auth_len, size_t tag_size, const void * ctext, size_t ctext_len, void * ptext, size_t * ptext_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_aead_cipher_hd_t handle</dt> 
<dd>is a <b>gnutls_aead_cipher_hd_t</b> type.</dd> 
<dt>const void * nonce</dt> 
<dd>the nonce to set</dd> 
<dt>size_t nonce_len</dt> 
<dd>The length of the nonce</dd> 
<dt>const void * auth</dt> 
<dd>additional data to be authenticated</dd> 
<dt>size_t auth_len</dt> 
<dd>The length of the data</dd> 
<dt>size_t tag_size</dt> 
<dd>The size of the tag to use (use zero for the default)</dd> 
<dt>const void * ctext</dt> 
<dd>the data to decrypt (including the authentication tag)</dd> 
<dt>size_t ctext_len</dt> 
<dd>the length of data to decrypt (includes tag size)</dd> 
<dt>void * ptext</dt> 
<dd>the decrypted data</dd> 
<dt>size_t * ptext_len</dt> 
<dd>the length of decrypted data (initially must hold the maximum available size)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will decrypt the given data using the algorithm specified by the context. This function must be provided the complete data to be decrypted, including the authentication tag. On several AEAD ciphers, the authentication tag is appended to the ciphertext, though this is not a general rule. This function will fail if the tag verification fails.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on verification failure or other error.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
