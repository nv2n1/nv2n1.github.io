---
title: "gnutls_aead_cipher_set_key(3)"
name: "gnutls_aead_cipher_set_key"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_aead_cipher_set_key/"
description: "gnutls_aead_cipher_set_key – API function"
---

<p>gnutls_aead_cipher_set_key – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_aead_cipher_set_key(gnutls_aead_cipher_hd_t handle, const gnutls_datum_t * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_aead_cipher_hd_t handle</dt> 
<dd>is a <b>gnutls_aead_cipher_hd_t</b> type.</dd> 
<dt>const gnutls_datum_t * key</dt> 
<dd>The key to be used for encryption</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a new key without re-initializing the context.</p> <h2>RETURNS</h2>
<p>Zero or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.7.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
