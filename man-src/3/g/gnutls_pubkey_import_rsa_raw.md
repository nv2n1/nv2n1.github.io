---

title: "gnutls_pubkey_import_rsa_raw(3)"
name: "gnutls_pubkey_import_rsa_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_import_rsa_raw/"
description: "gnutls_pubkey_import_rsa_raw – API function"
---

<p>gnutls_pubkey_import_rsa_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_import_rsa_raw(gnutls_pubkey_t key, const gnutls_datum_t * m, const gnutls_datum_t * e);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>The key</dd> 
<dt>const gnutls_datum_t * m</dt> 
<dd>holds the modulus</dd> 
<dt>const gnutls_datum_t * e</dt> 
<dd>holds the public exponent</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will replace the parameters in the given structure. The new parameters should be stored in the appropriate gnutls_datum.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an negative error code.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
