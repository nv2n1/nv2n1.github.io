---
title: "gnutls_x509_ext_ct_import_scts(3)"
name: "gnutls_x509_ext_ct_import_scts"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_ct_import_scts/"
description: "gnutls_x509_ext_ct_import_scts – API function"
---

<p>gnutls_x509_ext_ct_import_scts – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_ct_import_scts(const gnutls_datum_t * ext, gnutls_x509_ct_scts_t scts, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * ext</dt> 
<dd>a DER-encoded extension</dd> 
<dt>gnutls_x509_ct_scts_t scts</dt> 
<dd>The SCT list</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will read a SignedCertificateTimestampList structure from the DER data of the X.509 Certificate Transparency SCT extension (OID 1.3.6.1.4.1.11129.2.4.2).</p>
<p>The list of SCTs (Signed Certificate Timestamps) is placed on <i>scts</i> , which must be previously initialized with <b>gnutls_x509_ext_ct_scts_init()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success or a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
