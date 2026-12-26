---

title: "gnutls_pubkey_encrypt_data(3)"
name: "gnutls_pubkey_encrypt_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_encrypt_data/"
description: "gnutls_pubkey_encrypt_data – API function"
---

<p>gnutls_pubkey_encrypt_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_encrypt_data(gnutls_pubkey_t key, unsigned int flags, const gnutls_datum_t * plaintext, gnutls_datum_t * ciphertext);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>Holds the public key</dd> 
<dt>unsigned int flags</dt> 
<dd>should be 0 for now</dd> 
<dt>const gnutls_datum_t * plaintext</dt> 
<dd>The data to be encrypted</dd> 
<dt>gnutls_datum_t * ciphertext</dt> 
<dd>contains the encrypted data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will encrypt the given data, using the public key. On success the <i>ciphertext</i> will be allocated using <b>gnutls_malloc()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
