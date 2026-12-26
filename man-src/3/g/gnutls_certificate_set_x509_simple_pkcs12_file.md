---

title: "gnutls_certificate_set_x509_simple_pkcs12_file(3)"
name: "gnutls_certificate_set_x509_simple_pkcs12_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_simple_pkcs12_file/"
description: "gnutls_certificate_set_x509_simple_pkcs12_file – API function"
---

<p>gnutls_certificate_set_x509_simple_pkcs12_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_simple_pkcs12_file(gnutls_certificate_credentials_t res, const char * pkcs12file, gnutls_x509_crt_fmt_t type, const char * password);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>const char * pkcs12file</dt> 
<dd>filename of file containing PKCS<b>12</b> blob.</dd> 
<dt>gnutls_x509_crt_fmt_t type</dt> 
<dd>is PEM or DER of the <i>pkcs12file</i> .</dd> 
<dt>const char * password</dt> 
<dd>optional password used to decrypt PKCS<b>12</b> file, bags and keys.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a certificate/private key pair and/or a CRL in the gnutls_certificate_credentials_t type. This function may be called more than once (in case multiple keys/certificates exist for the server).</p>
<p>PKCS<b>12</b> files with a MAC, encrypted bags and PKCS <b>8</b> private keys are supported. However, only password based security, and the same password for all operations, are supported.</p>
<p>PKCS<b>12</b> file may contain many keys and/or certificates, and this function will try to auto-detect based on the key ID the certificate and key pair to use. If the PKCS<b>12</b> file contain the issuer of the selected certificate, it will be appended to the certificate to form a chain.</p>
<p>If more than one private keys are stored in the PKCS<b>12</b> file, then only one key will be read (and it is undefined which one).</p>
<p>It is believed that the limitations of this function is acceptable for most usage, and that any more flexibility would introduce complexity that would make it harder to use this functionality at all.</p>
<p>Note that, this function by default returns zero on success and a negative value on error. Since 3.5.6, when the flag <b>GNUTLS_CERTIFICATE_API_V2</b> is set using <b>gnutls_certificate_set_flags()</b> it returns an index (greater or equal to zero). That index can be used to other functions to refer to the added key-pair.</p> <h2>RETURNS</h2>
<p>On success this functions returns zero, and otherwise a negative value on error (see above for modifying that behavior).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
