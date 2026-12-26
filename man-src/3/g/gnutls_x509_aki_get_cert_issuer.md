---

title: "gnutls_x509_aki_get_cert_issuer(3)"
name: "gnutls_x509_aki_get_cert_issuer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_aki_get_cert_issuer/"
description: "gnutls_x509_aki_get_cert_issuer – API function"
---

<p>gnutls_x509_aki_get_cert_issuer – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_aki_get_cert_issuer(gnutls_x509_aki_t aki, unsigned int seq, unsigned int * san_type, gnutls_datum_t * san, gnutls_datum_t * othername_oid, gnutls_datum_t * serial);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_aki_t aki</dt> 
<dd>The authority key ID</dd> 
<dt>unsigned int seq</dt> 
<dd>The index of the name to get</dd> 
<dt>unsigned int * san_type</dt> 
<dd>Will hold the type of the name (of <b>gnutls_subject_alt_names_t</b>)</dd> 
<dt>gnutls_datum_t * san</dt> 
<dd>The alternative name data</dd> 
<dt>gnutls_datum_t * othername_oid</dt> 
<dd>The object identifier if <i>san_type</i> is <b>GNUTLS_SAN_OTHERNAME</b></dd> 
<dt>gnutls_datum_t * serial</dt> 
<dd>The authorityCertSerialNumber number</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a specific authorityCertIssuer name as stored in the <i>aki</i> type, as well as the authorityCertSerialNumber. All the returned values should be treated as constant, and may be set to <b>NULL</b> when are not required.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if the index is out of bounds, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
