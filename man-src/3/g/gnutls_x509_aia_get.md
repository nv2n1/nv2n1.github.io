---

title: "gnutls_x509_aia_get(3)"
name: "gnutls_x509_aia_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_aia_get/"
description: "gnutls_x509_aia_get – API function"
---

<p>gnutls_x509_aia_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_aia_get(gnutls_x509_aia_t aia, unsigned int seq, gnutls_datum_t * oid, unsigned * san_type, gnutls_datum_t * san);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_aia_t aia</dt> 
<dd>The authority info access</dd> 
<dt>unsigned int seq</dt> 
<dd>specifies the sequence number of the access descriptor (0 for the first one, 1 for the second etc.)</dd> 
<dt>gnutls_datum_t * oid</dt> 
<dd>the type of available data; to be treated as constant.</dd> 
<dt>unsigned * san_type</dt> 
<dd>Will hold the type of the name of <b>gnutls_subject_alt_names_t</b> (may be null).</dd> 
<dt>gnutls_datum_t * san</dt> 
<dd>the access location name; to be treated as constant (may be null).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function reads from the Authority Information Access type.</p>
<p>The <i>seq</i> input parameter is used to indicate which member of the sequence the caller is interested in. The first member is 0, the second member 1 and so on. When the <i>seq</i> value is out of bounds, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned.</p>
<p>Typically <i>oid</i> is <b>GNUTLS_OID_AD_CAISSUERS</b> or <b>GNUTLS_OID_AD_OCSP</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
