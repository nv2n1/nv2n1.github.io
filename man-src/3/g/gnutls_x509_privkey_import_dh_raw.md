---
title: "gnutls_x509_privkey_import_dh_raw(3)"
name: "gnutls_x509_privkey_import_dh_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_import_dh_raw/"
description: "gnutls_x509_privkey_import_dh_raw – API function"
---

<p>gnutls_x509_privkey_import_dh_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_import_dh_raw(gnutls_x509_privkey_t key, const gnutls_dh_params_t params, const gnutls_datum_t * y, const gnutls_datum_t * x);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>The data to store the parsed key</dd> 
<dt>const gnutls_dh_params_t params</dt> 
<dd>holds the <b>gnutls_dh_params_t</b></dd> 
<dt>const gnutls_datum_t * y</dt> 
<dd>holds the y (optional)</dd> 
<dt>const gnutls_datum_t * x</dt> 
<dd>holds the x</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given Diffie-Hellman raw parameters to the native <b>gnutls_x509_privkey_t</b> format. The output will be stored in <i>key</i> .</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
