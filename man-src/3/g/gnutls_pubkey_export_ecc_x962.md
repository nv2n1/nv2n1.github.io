---

title: "gnutls_pubkey_export_ecc_x962(3)"
name: "gnutls_pubkey_export_ecc_x962"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_export_ecc_x962/"
description: "gnutls_pubkey_export_ecc_x962 – API function"
---

<p>gnutls_pubkey_export_ecc_x962 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_export_ecc_x962(gnutls_pubkey_t key, gnutls_datum_t * parameters, gnutls_datum_t * ecpoint);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>Holds the public key</dd> 
<dt>gnutls_datum_t * parameters</dt> 
<dd>DER encoding of an ANSI X9.62 parameters</dd> 
<dt>gnutls_datum_t * ecpoint</dt> 
<dd>DER encoding of ANSI X9.62 ECPoint</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the ECC public key's parameters found in the given certificate. The new parameters will be allocated using <b>gnutls_malloc()</b> and will be stored in the appropriate datum.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
