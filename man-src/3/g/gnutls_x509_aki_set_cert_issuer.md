---

title: "gnutls_x509_aki_set_cert_issuer(3)"
name: "gnutls_x509_aki_set_cert_issuer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_aki_set_cert_issuer/"
description: "gnutls_x509_aki_set_cert_issuer – API function"
---

<p>gnutls_x509_aki_set_cert_issuer – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_aki_set_cert_issuer(gnutls_x509_aki_t aki, unsigned int san_type, const gnutls_datum_t * san, const char * othername_oid, const gnutls_datum_t * serial);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_aki_t aki</dt> 
<dd>The authority key ID</dd> 
<dt>unsigned int san_type</dt> 
<dd>the type of the name (of <b>gnutls_subject_alt_names_t</b>), may be null</dd> 
<dt>const gnutls_datum_t * san</dt> 
<dd>The alternative name data</dd> 
<dt>const char * othername_oid</dt> 
<dd>The object identifier if <i>san_type</i> is <b>GNUTLS_SAN_OTHERNAME</b></dd> 
<dt>const gnutls_datum_t * serial</dt> 
<dd>The authorityCertSerialNumber number (may be null)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the authorityCertIssuer name and the authorityCertSerialNumber to be stored in the <i>aki</i> type. When storing multiple names, the serial should be set on the first call, and subsequent calls should use a <b>NULL</b> serial.</p>
<p>Since version 3.5.7 the <b>GNUTLS_SAN_RFC822NAME</b>, <b>GNUTLS_SAN_DNSNAME</b>, and <b>GNUTLS_SAN_OTHERNAME_XMPP</b> are converted to ACE format when necessary.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
