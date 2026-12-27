---
title: "gnutls_x509_ext_import_inhibit_anypolicy(3)"
name: "gnutls_x509_ext_import_inhibit_anypolicy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_import_inhibit_anypolicy/"
description: "gnutls_x509_ext_import_inhibit_anypolicy – API function"
---

<p>gnutls_x509_ext_import_inhibit_anypolicy – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_import_inhibit_anypolicy(const gnutls_datum_t * ext, unsigned int * skipcerts);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * ext</dt> 
<dd>the DER encoded extension data</dd> 
<dt>unsigned int * skipcerts</dt> 
<dd>will hold the number of certificates after which anypolicy is no longer acceptable.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return certificate's value of SkipCerts, by reading the DER data of the Inhibit anyPolicy X.509 extension (2.5.29.54).</p>
<p>The <i>skipcerts</i> value is the number of additional certificates that may appear in the path before the anyPolicy (<b>GNUTLS_X509_OID_POLICY_ANY</b>) is no longer acceptable.</p> <h2>RETURNS</h2>
<p>zero, or a negative error code in case of parsing error. If the certificate does not contain the Inhibit anyPolicy extension <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
