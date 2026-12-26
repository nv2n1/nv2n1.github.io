---

title: "gnutls_privkey_import_ecc_raw(3)"
name: "gnutls_privkey_import_ecc_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_import_ecc_raw/"
description: "gnutls_privkey_import_ecc_raw – API function"
---

<p>gnutls_privkey_import_ecc_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_import_ecc_raw(gnutls_privkey_t key, gnutls_ecc_curve_t curve, const gnutls_datum_t * x, const gnutls_datum_t * y, const gnutls_datum_t * k);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t key</dt> 
<dd>The key</dd> 
<dt>gnutls_ecc_curve_t curve</dt> 
<dd>holds the curve</dd> 
<dt>const gnutls_datum_t * x</dt> 
<dd>holds the x-coordinate</dd> 
<dt>const gnutls_datum_t * y</dt> 
<dd>holds the y-coordinate</dd> 
<dt>const gnutls_datum_t * k</dt> 
<dd>holds the k (private key)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given elliptic curve parameters to the native <b>gnutls_privkey_t</b> format. The output will be stored in <i>key</i> .</p>
<p>In EdDSA curves the <i>y</i> parameter should be <b>NULL</b> and the <i>x</i> and <i>k</i> parameters must be in the native format for the curve.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
