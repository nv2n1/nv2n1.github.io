---

title: "gnutls_certificate_set_x509_key_file2(3)"
name: "gnutls_certificate_set_x509_key_file2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_key_file2/"
description: "gnutls_certificate_set_x509_key_file2 – API function"
---

<p>gnutls_certificate_set_x509_key_file2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_key_file2(gnutls_certificate_credentials_t res, const char * certfile, const char * keyfile, gnutls_x509_crt_fmt_t type, const char * pass, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>const char * certfile</dt> 
<dd>is a file that containing the certificate list (path) for the specified private key, in PKCS7 format, or a list of certificates</dd> 
<dt>const char * keyfile</dt> 
<dd>is a file that contains the private key</dd> 
<dt>gnutls_x509_crt_fmt_t type</dt> 
<dd>is PEM or DER</dd> 
<dt>const char * pass</dt> 
<dd>is the password of the key</dd> 
<dt>unsigned int flags</dt> 
<dd>an ORed sequence of gnutls_pkcs_encrypt_flags_t</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a certificate/private key pair in the gnutls_certificate_credentials_t type. This function may be called more than once, in case multiple keys/certificates exist for the server. For clients that need to send more than its own end entity certificate, e.g., also an intermediate CA cert, then the <br/> <i>certfile</i> must contain the ordered certificate chain.</p>
<p>Note that the names in the certificate provided will be considered when selecting the appropriate certificate to use (in case of multiple certificate/key pairs).</p>
<p>This function can also accept URLs at <i>keyfile</i> and <i>certfile</i> . In that case it will use the private key and certificate indicated by the URLs. Note that the supported URLs are the ones indicated by <b>gnutls_url_is_supported()</b>. Before GnuTLS 3.4.0 when a URL was specified, the <i>pass</i> part was ignored and a PIN callback had to be registered, this is no longer the case in current releases.</p>
<p>In case the <i>certfile</i> is provided as a PKCS <b>11</b> URL, then the certificate, and its present issuers in the token are imported (i.e., forming the required trust chain).</p>
<p>If that function fails to load the <i>res</i> structure is at an undefined state, it must not be reused to load other keys or certificates.</p>
<p>Note that, this function by default returns zero on success and a negative value on error. Since 3.5.6, when the flag <b>GNUTLS_CERTIFICATE_API_V2</b> is set using <b>gnutls_certificate_set_flags()</b> it returns an index (greater or equal to zero). That index can be used to other functions to refer to the added key-pair.</p> <h2>RETURNS</h2>
<p>On success this functions returns zero, and otherwise a negative value on error (see above for modifying that behavior).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
