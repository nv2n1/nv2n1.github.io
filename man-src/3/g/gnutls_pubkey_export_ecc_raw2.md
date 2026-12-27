---
title: "gnutls_pubkey_export_ecc_raw2(3)"
name: "gnutls_pubkey_export_ecc_raw2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_export_ecc_raw2/"
description: "gnutls_pubkey_export_ecc_raw2 – API function"
---

<p>gnutls_pubkey_export_ecc_raw2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_export_ecc_raw2(gnutls_pubkey_t key, gnutls_ecc_curve_t * curve, gnutls_datum_t * x, gnutls_datum_t * y, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>Holds the public key</dd> 
<dt>gnutls_ecc_curve_t * curve</dt> 
<dd>will hold the curve (may be <b>NULL</b>)</dd> 
<dt>gnutls_datum_t * x</dt> 
<dd>will hold x-coordinate (may be <b>NULL</b>)</dd> 
<dt>gnutls_datum_t * y</dt> 
<dd>will hold y-coordinate (may be <b>NULL</b>)</dd> 
<dt>unsigned int flags</dt> 
<dd>flags from <b>gnutls_abstract_export_flags_t</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the ECC public key's parameters found in the given key. The new parameters will be allocated using <b>gnutls_malloc()</b> and will be stored in the appropriate datum.</p>
<p>In EdDSA curves the <i>y</i> parameter will be <b>NULL</b> and the other parameters will be in the native format for the curve.</p>
<p>This function allows for <b>NULL</b> parameters since 3.4.1.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
