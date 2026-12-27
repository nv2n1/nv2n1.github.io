---
title: "gnutls_cipher_encrypt3(3)"
name: "gnutls_cipher_encrypt3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_cipher_encrypt3/"
description: "gnutls_cipher_encrypt3 – API function"
---

<p>gnutls_cipher_encrypt3 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_cipher_encrypt3(gnutls_cipher_hd_t handle, const void * ptext, size_t ptext_len, void * ctext, size_t * ctext_len, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_cipher_hd_t handle</dt> 
<dd>is a <b>gnutls_cipher_hd_t</b> type</dd> 
<dt>const void * ptext</dt> 
<dd>the data to encrypt</dd> 
<dt>size_t ptext_len</dt> 
<dd>the length of data to encrypt</dd> 
<dt>void * ctext</dt> 
<dd>the encrypted data</dd> 
<dt>size_t * ctext_len</dt> 
<dd>the length of encrypted data (initially must hold the maximum available size)</dd> 
<dt>unsigned flags</dt> 
<dd>flags for padding</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will encrypt the given data using the algorithm specified by the context. For block ciphers, <i>ptext_len</i> is typically a multiple of the block size. If not, the caller can instruct the function to pad the last block according to <i>flags</i> . Currently, the only available padding scheme is <b>GNUTLS_CIPHER_PADDING_PKCS7</b>.</p>
<p>If <i>ctext</i> is not <b>NULL</b>, it must hold enough space to store resulting cipher text. To check the required size, this function can be called with <i>ctext</i> set to <b>NULL</b>. Then <i>ctext_len</i> will be updated without performing actual encryption.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.7.7</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
