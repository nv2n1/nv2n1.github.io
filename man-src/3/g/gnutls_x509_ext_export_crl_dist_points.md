---

title: "gnutls_x509_ext_export_crl_dist_points(3)"
name: "gnutls_x509_ext_export_crl_dist_points"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_export_crl_dist_points/"
description: "gnutls_x509_ext_export_crl_dist_points – API function"
---

<p>gnutls_x509_ext_export_crl_dist_points – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_export_crl_dist_points(gnutls_x509_crl_dist_points_t cdp, gnutls_datum_t * ext);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_dist_points_t cdp</dt> 
<dd>A pointer to an initialized CRL distribution points.</dd> 
<dt>gnutls_datum_t * ext</dt> 
<dd>The DER-encoded extension data; must be freed using <b>gnutls_free()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the provided policies, to a certificate policy DER encoded extension (2.5.29.31).</p>
<p>The <i>ext</i> data will be allocated using <b>gnutls_malloc()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
