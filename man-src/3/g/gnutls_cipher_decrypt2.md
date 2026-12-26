---

title: "gnutls_cipher_decrypt2(3)"
name: "gnutls_cipher_decrypt2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_cipher_decrypt2/"
description: "gnutls_cipher_decrypt2 – API function"
---

<p>gnutls_cipher_decrypt2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_cipher_decrypt2(gnutls_cipher_hd_t handle, const void * ctext, size_t ctext_len, void * ptext, size_t ptext_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_cipher_hd_t handle</dt> 
<dd>is a <b>gnutls_cipher_hd_t</b> type</dd> 
<dt>const void * ctext</dt> 
<dd>the data to decrypt</dd> 
<dt>size_t ctext_len</dt> 
<dd>the length of data to decrypt</dd> 
<dt>void * ptext</dt> 
<dd>the decrypted data</dd> 
<dt>size_t ptext_len</dt> 
<dd>the available length for decrypted data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will decrypt the given data using the algorithm specified by the context. For block ciphers the <i>ctext_len</i> must be a multiple of the block size. For the supported ciphers the plaintext data length will equal the ciphertext size.</p>
<p>Note that in AEAD ciphers, this will not check the tag. You will need to compare the tag sent with the value returned from <b>gnutls_cipher_tag()</b>.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
