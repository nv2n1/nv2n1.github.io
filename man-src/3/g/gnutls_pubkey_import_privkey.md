---

title: "gnutls_pubkey_import_privkey(3)"
name: "gnutls_pubkey_import_privkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_import_privkey/"
description: "gnutls_pubkey_import_privkey – API function"
---

<p>gnutls_pubkey_import_privkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_import_privkey(gnutls_pubkey_t key, gnutls_privkey_t pkey, unsigned int usage, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>The public key</dd> 
<dt>gnutls_privkey_t pkey</dt> 
<dd>The private key</dd> 
<dt>unsigned int usage</dt> 
<dd>GNUTLS_KEY_* key usage flags.</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Imports the public key from a private. This function will import the given public key to the abstract <b>gnutls_pubkey_t</b> type.</p>
<p>Note that in certain keys this operation may not be possible, e.g., in other than RSA PKCS<b>11</b> keys.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
