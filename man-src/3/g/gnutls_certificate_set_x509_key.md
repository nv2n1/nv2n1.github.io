---

title: "gnutls_certificate_set_x509_key(3)"
name: "gnutls_certificate_set_x509_key"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_key/"
description: "gnutls_certificate_set_x509_key – API function"
---

<p>gnutls_certificate_set_x509_key – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_key(gnutls_certificate_credentials_t res, gnutls_x509_crt_t * cert_list, int cert_list_size, gnutls_x509_privkey_t key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>gnutls_x509_crt_t * cert_list</dt> 
<dd>contains a certificate list (path) for the specified private key</dd> 
<dt>int cert_list_size</dt> 
<dd>holds the size of the certificate list</dd> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>is a <b>gnutls_x509_privkey_t</b> key</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a certificate/private key pair in the gnutls_certificate_credentials_t type. This function may be called more than once, in case multiple keys/certificates exist for the server. For clients that wants to send more than their own end entity certificate (e.g., also an intermediate CA cert) then put the certificate chain in <i>cert_list</i> .</p>
<p>Note that the certificates and keys provided, can be safely deinitialized after this function is called.</p>
<p>If that function fails to load the <i>res</i> type is at an undefined state, it must not be reused to load other keys or certificates.</p>
<p>Note that, this function by default returns zero on success and a negative value on error. Since 3.5.6, when the flag <b>GNUTLS_CERTIFICATE_API_V2</b> is set using <b>gnutls_certificate_set_flags()</b> it returns an index (greater or equal to zero). That index can be used to other functions to refer to the added key-pair.</p> <h2>RETURNS</h2>
<p>On success this functions returns zero, and otherwise a negative value on error (see above for modifying that behavior).</p> <h2>SINCE</h2>
<p>2.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
