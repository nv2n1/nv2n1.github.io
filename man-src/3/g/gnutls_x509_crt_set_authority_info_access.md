---

title: "gnutls_x509_crt_set_authority_info_access(3)"
name: "gnutls_x509_crt_set_authority_info_access"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_authority_info_access/"
description: "gnutls_x509_crt_set_authority_info_access – API function"
---

<p>gnutls_x509_crt_set_authority_info_access – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_authority_info_access(gnutls_x509_crt_t crt, int what, gnutls_datum_t * data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>Holds the certificate</dd> 
<dt>int what</dt> 
<dd>what data to get, a <b>gnutls_info_access_what_t</b> type.</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>output data to be freed with <b>gnutls_free()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the Authority Information Access (AIA) extension, see RFC 5280 section 4.2.2.1 for more information.</p>
<p>The type of data stored in <i>data</i> is specified via <i>what</i> which should be <b>gnutls_info_access_what_t</b> values.</p>
<p>If <i>what</i> is <b>GNUTLS_IA_OCSP_URI</b>, <i>data</i> will hold the OCSP URI. If <i>what</i> is <b>GNUTLS_IA_CAISSUERS_URI</b>, <i>data</i> will hold the caIssuers URI.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
