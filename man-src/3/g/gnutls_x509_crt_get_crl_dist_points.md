---

title: "gnutls_x509_crt_get_crl_dist_points(3)"
name: "gnutls_x509_crt_get_crl_dist_points"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_get_crl_dist_points/"
description: "gnutls_x509_crt_get_crl_dist_points – API function"
---

<p>gnutls_x509_crt_get_crl_dist_points – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_get_crl_dist_points(gnutls_x509_crt_t cert, unsigned int seq, void * san, size_t * san_size, unsigned int * reason_flags, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>unsigned int seq</dt> 
<dd>specifies the sequence number of the distribution point (0 for the first one, 1 for the second etc.)</dd> 
<dt>void * san</dt> 
<dd>is the place where the distribution point will be copied to</dd> 
<dt>size_t * san_size</dt> 
<dd>holds the size of ret.</dd> 
<dt>unsigned int * reason_flags</dt> 
<dd>Revocation reasons. An ORed sequence of flags from <b>gnutls_x509_crl_reason_flags_t</b>.</dd> 
<dt>unsigned int * critical</dt> 
<dd>will be non-zero if the extension is marked as critical (may be null)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function retrieves the CRL distribution points (2.5.29.31), contained in the given certificate in the X509v3 Certificate Extensions.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> and updates <i>ret_size</i> if <br/> <i>ret_size</i> is not enough to hold the distribution point, or the type of the distribution point if everything was ok. The type is one of the enumerated <b>gnutls_x509_subject_alt_name_t</b>. If the certificate does not have an Alternative name with the specified sequence number then <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
