---

title: "gnutls_x509_privkey_import_rsa_raw2(3)"
name: "gnutls_x509_privkey_import_rsa_raw2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_import_rsa_raw2/"
description: "gnutls_x509_privkey_import_rsa_raw2 – API function"
---

<p>gnutls_x509_privkey_import_rsa_raw2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_import_rsa_raw2(gnutls_x509_privkey_t key, const gnutls_datum_t * m, const gnutls_datum_t * e, const gnutls_datum_t * d, const gnutls_datum_t * p, const gnutls_datum_t * q, const gnutls_datum_t * u, const gnutls_datum_t * e1, const gnutls_datum_t * e2);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>The data to store the parsed key</dd> 
<dt>const gnutls_datum_t * m</dt> 
<dd>holds the modulus</dd> 
<dt>const gnutls_datum_t * e</dt> 
<dd>holds the public exponent</dd> 
<dt>const gnutls_datum_t * d</dt> 
<dd>holds the private exponent</dd> 
<dt>const gnutls_datum_t * p</dt> 
<dd>holds the first prime (p)</dd> 
<dt>const gnutls_datum_t * q</dt> 
<dd>holds the second prime (q)</dd> 
<dt>const gnutls_datum_t * u</dt> 
<dd>holds the coefficient (optional)</dd> 
<dt>const gnutls_datum_t * e1</dt> 
<dd>holds e1 = d mod (p-1) (optional)</dd> 
<dt>const gnutls_datum_t * e2</dt> 
<dd>holds e2 = d mod (q-1) (optional)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given RSA raw parameters to the native <b>gnutls_x509_privkey_t</b> format. The output will be stored in <br/> <i>key</i> .</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
