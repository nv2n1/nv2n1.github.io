---

title: "gnutls_x509_crl_dist_points_set(3)"
name: "gnutls_x509_crl_dist_points_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_dist_points_set/"
description: "gnutls_x509_crl_dist_points_set – API function"
---

<p>gnutls_x509_crl_dist_points_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_crl_dist_points_set(gnutls_x509_crl_dist_points_t cdp, gnutls_x509_subject_alt_name_t type, const gnutls_datum_t * san, unsigned int reasons);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_dist_points_t cdp</dt> 
<dd>The CRL distribution points</dd> 
<dt>gnutls_x509_subject_alt_name_t type</dt> 
<dd>The type of the name (of <b>gnutls_subject_alt_names_t</b>)</dd> 
<dt>const gnutls_datum_t * san</dt> 
<dd>The point name data</dd> 
<dt>unsigned int reasons</dt> 
<dd>Revocation reasons. An ORed sequence of flags from <b>gnutls_x509_crl_reason_flags_t</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will store the specified CRL distribution point value the <i>cdp</i> type.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0), otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
