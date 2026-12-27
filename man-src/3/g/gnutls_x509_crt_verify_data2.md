---
title: "gnutls_x509_crt_verify_data2(3)"
name: "gnutls_x509_crt_verify_data2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_verify_data2/"
description: "gnutls_x509_crt_verify_data2 – API function"
---

<p>gnutls_x509_crt_verify_data2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_verify_data2(gnutls_x509_crt_t crt, gnutls_sign_algorithm_t algo, unsigned int flags, const gnutls_datum_t * data, const gnutls_datum_t * signature);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>Holds the certificate to verify with</dd> 
<dt>gnutls_sign_algorithm_t algo</dt> 
<dd>The signature algorithm used</dd> 
<dt>unsigned int flags</dt> 
<dd>Zero or an OR list of <b>gnutls_certificate_verify_flags</b></dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>holds the signed data</dd> 
<dt>const gnutls_datum_t * signature</dt> 
<dd>contains the signature</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify the given signed data, using the parameters from the certificate.</p> <h2>RETURNS</h2>
<p>In case of a verification failure <b>GNUTLS_E_PK_SIG_VERIFY_FAILED</b> is returned, <b>GNUTLS_E_EXPIRED</b> or <b>GNUTLS_E_NOT_YET_ACTIVATED</b> on expired or not yet activated certificate and zero or positive code on success.</p>
<p>Note that since GnuTLS 3.5.6 this function introduces checks in the end certificate ( <i>crt</i> ), including time checks and key usage checks.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
