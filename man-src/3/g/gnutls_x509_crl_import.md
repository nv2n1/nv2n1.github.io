---

title: "gnutls_x509_crl_import(3)"
name: "gnutls_x509_crl_import"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_import/"
description: "gnutls_x509_crl_import – API function"
---

<p>gnutls_x509_crl_import – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_import(gnutls_x509_crl_t crl, const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>The data to store the parsed CRL.</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The DER or PEM encoded CRL.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of DER or PEM</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given DER or PEM encoded CRL to the native <b>gnutls_x509_crl_t</b> format. The output will be stored in 'crl'.</p>
<p>If the CRL is PEM encoded it should have a header of &quot;X509 CRL&quot;.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
