---

title: "gnutls_x509_aia_set(3)"
name: "gnutls_x509_aia_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_aia_set/"
description: "gnutls_x509_aia_set – API function"
---

<p>gnutls_x509_aia_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_aia_set(gnutls_x509_aia_t aia, const char * oid, unsigned san_type, const gnutls_datum_t * san);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_aia_t aia</dt> 
<dd>The authority info access</dd> 
<dt>const char * oid</dt> 
<dd>the type of data.</dd> 
<dt>unsigned san_type</dt> 
<dd>The type of the name (of <b>gnutls_subject_alt_names_t</b>)</dd> 
<dt>const gnutls_datum_t * san</dt> 
<dd>The alternative name data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will store the specified alternative name in the <i>aia</i> type.</p>
<p>Typically the value for <i>oid</i> should be <b>GNUTLS_OID_AD_OCSP</b>, or <b>GNUTLS_OID_AD_CAISSUERS</b>.</p>
<p>Since version 3.5.7 the <b>GNUTLS_SAN_RFC822NAME</b>, and <b>GNUTLS_SAN_DNSNAME</b>, are converted to ACE format when necessary.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0), otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
