---

title: "gnutls_x509_crt_get_raw_issuer_dn(3)"
name: "gnutls_x509_crt_get_raw_issuer_dn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_raw_issuer_dn/"
description: "gnutls_x509_crt_get_raw_issuer_dn – API function"
---

<p>gnutls_x509_crt_get_raw_issuer_dn – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_raw_issuer_dn(gnutls_x509_crt_t cert, gnutls_datum_t * dn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>gnutls_datum_t * dn</dt> 
<dd>will hold the starting point of the DN</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a pointer to the DER encoded DN structure and the length. This points to allocated data that must be free'd using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.or a negative error code on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
