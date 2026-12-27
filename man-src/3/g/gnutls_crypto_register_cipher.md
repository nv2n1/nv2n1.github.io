---
title: "gnutls_crypto_register_cipher(3)"
name: "gnutls_crypto_register_cipher"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_crypto_register_cipher/"
description: "gnutls_crypto_register_cipher – API function"
---

<p>gnutls_crypto_register_cipher – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_crypto_register_cipher(gnutls_cipher_algorithm_t algorithm, int priority, gnutls_cipher_init_func init, gnutls_cipher_setkey_func setkey, gnutls_cipher_setiv_func setiv, gnutls_cipher_encrypt_func encrypt, gnutls_cipher_decrypt_func decrypt, gnutls_cipher_deinit_func deinit);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_cipher_algorithm_t algorithm</dt> 
<dd>is the gnutls algorithm identifier</dd> 
<dt>int priority</dt> 
<dd>is the priority of the algorithm</dd> 
<dt>gnutls_cipher_init_func init</dt> 
<dd>A function which initializes the cipher</dd> 
<dt>gnutls_cipher_setkey_func setkey</dt> 
<dd>A function which sets the key of the cipher</dd> 
<dt>gnutls_cipher_setiv_func setiv</dt> 
<dd>A function which sets the nonce/IV of the cipher (non-AEAD)</dd> 
<dt>gnutls_cipher_encrypt_func encrypt</dt> 
<dd>A function which performs encryption (non-AEAD)</dd> 
<dt>gnutls_cipher_decrypt_func decrypt</dt> 
<dd>A function which performs decryption (non-AEAD)</dd> 
<dt>gnutls_cipher_deinit_func deinit</dt> 
<dd>A function which deinitializes the cipher</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will register a cipher algorithm to be used by gnutls. Any algorithm registered will override the included algorithms and by convention kernel implemented algorithms have priority of 90 and CPU-assisted of 80. The algorithm with the lowest priority will be used by gnutls.</p>
<p>In the case the registered init or setkey functions return <b>GNUTLS_E_NEED_FALLBACK</b>, GnuTLS will attempt to use the next in priority registered cipher.</p>
<p>The functions which are marked as non-AEAD they are not required when registering a cipher to be used with the new AEAD API introduced in GnuTLS 3.4.0. Internally GnuTLS uses the new AEAD API.</p> <h2>DEPRECATED</h2>
<p>since 3.7.0 it is no longer possible to override cipher implementation</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
