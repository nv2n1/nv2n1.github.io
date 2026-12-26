---

title: "gnutls_x509_privkey_sign_hash(3)"
name: "gnutls_x509_privkey_sign_hash"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_sign_hash/"
description: "gnutls_x509_privkey_sign_hash – API function"
---

<p>gnutls_x509_privkey_sign_hash – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/compat.h&gt;
int gnutls_x509_privkey_sign_hash(gnutls_x509_privkey_t key, const gnutls_datum_t * hash, gnutls_datum_t * signature);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>a key</dd> 
<dt>const gnutls_datum_t * hash</dt> 
<dd>holds the data to be signed</dd> 
<dt>gnutls_datum_t * signature</dt> 
<dd>will contain newly allocated signature</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will sign the given hash using the private key. Do not use this function directly unless you know what it is. Typical signing requires the data to be hashed and stored in special formats (e.g. BER Digest-Info for RSA).</p>
<p>This API is provided only for backwards compatibility, and thus restricted to RSA, DSA and ECDSA key types. For other key types please use <b>gnutls_privkey_sign_hash()</b> and <b>gnutls_privkey_sign_data()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p>
<p>Deprecated in: 2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
