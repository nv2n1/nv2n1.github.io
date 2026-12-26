---

title: "gnutls_x509_crl_dist_points_get(3)"
name: "gnutls_x509_crl_dist_points_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_dist_points_get/"
description: "gnutls_x509_crl_dist_points_get – API function"
---

<p>gnutls_x509_crl_dist_points_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_crl_dist_points_get(gnutls_x509_crl_dist_points_t cdp, unsigned int seq, unsigned int * type, gnutls_datum_t * san, unsigned int * reasons);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_dist_points_t cdp</dt> 
<dd>The CRL distribution points</dd> 
<dt>unsigned int seq</dt> 
<dd>specifies the sequence number of the distribution point (0 for the first one, 1 for the second etc.)</dd> 
<dt>unsigned int * type</dt> 
<dd>The name type of the corresponding name (gnutls_x509_subject_alt_name_t)</dd> 
<dt>gnutls_datum_t * san</dt> 
<dd>The distribution point names (to be treated as constant)</dd> 
<dt>unsigned int * reasons</dt> 
<dd>Revocation reasons. An ORed sequence of flags from <b>gnutls_x509_crl_reason_flags_t</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function retrieves the individual CRL distribution points (2.5.29.31), contained in provided type.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the index is out of bounds, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
