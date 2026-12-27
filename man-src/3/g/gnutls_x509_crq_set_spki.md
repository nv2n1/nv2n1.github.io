---
title: "gnutls_x509_crq_set_spki(3)"
name: "gnutls_x509_crq_set_spki"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_set_spki/"
description: "gnutls_x509_crq_set_spki – API function"
---

<p>gnutls_x509_crq_set_spki – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_set_spki(gnutls_x509_crq_t crq, const gnutls_x509_spki_t spki, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>a certificate request of type <b>gnutls_x509_crq_t</b></dd> 
<dt>const gnutls_x509_spki_t spki</dt> 
<dd>a SubjectPublicKeyInfo structure of type <b>gnutls_x509_spki_t</b></dd> 
<dt>unsigned int flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the certificate request's subject public key information explicitly. This is intended to be used in the cases where a single public key (e.g., RSA) can be used for multiple signature algorithms (RSA PKCS1-1.5, and RSA-PSS).</p>
<p>To export the public key (i.e., the SubjectPublicKeyInfo part), check <b>gnutls_pubkey_import_x509()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
