---
title: "gnutls_privkey_decrypt_data2(3)"
name: "gnutls_privkey_decrypt_data2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_decrypt_data2/"
description: "gnutls_privkey_decrypt_data2 – API function"
---

<p>gnutls_privkey_decrypt_data2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_decrypt_data2(gnutls_privkey_t key, unsigned int flags, const gnutls_datum_t * ciphertext, unsigned char * plaintext, size_t plaintext_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t key</dt> 
<dd>Holds the key</dd> 
<dt>unsigned int flags</dt> 
<dd>zero for now</dd> 
<dt>const gnutls_datum_t * ciphertext</dt> 
<dd>holds the data to be decrypted</dd> 
<dt>unsigned char * plaintext</dt> 
<dd>a preallocated buffer that will be filled with the plaintext</dd> 
<dt>size_t plaintext_size</dt> 
<dd>in/out size of the plaintext</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will decrypt the given data using the algorithm supported by the private key. Unlike with <b>gnutls_privkey_decrypt_data()</b> this function operates in constant time and constant memory access.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.6.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
