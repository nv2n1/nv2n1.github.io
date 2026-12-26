---

title: "gnutls_x509_crl_get_raw_issuer_dn(3)"
name: "gnutls_x509_crl_get_raw_issuer_dn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_get_raw_issuer_dn/"
description: "gnutls_x509_crl_get_raw_issuer_dn – API function"
---

<p>gnutls_x509_crl_get_raw_issuer_dn – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_get_raw_issuer_dn(gnutls_x509_crl_t crl, gnutls_datum_t * dn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>should contain a gnutls_x509_crl_t type</dd> 
<dt>gnutls_datum_t * dn</dt> 
<dd>will hold the starting point of the DN</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a pointer to the DER encoded DN structure and the length.</p> <h2>RETURNS</h2>
<p>a negative error code on error, and (0) on success.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
