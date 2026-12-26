---

title: "gnutls_certificate_set_x509_key_mem2(3)"
name: "gnutls_certificate_set_x509_key_mem2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_key_mem2/"
description: "gnutls_certificate_set_x509_key_mem2 – API function"
---

<p>gnutls_certificate_set_x509_key_mem2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_key_mem2(gnutls_certificate_credentials_t res, const gnutls_datum_t * cert, const gnutls_datum_t * key, gnutls_x509_crt_fmt_t type, const char * pass, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t res</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>const gnutls_datum_t * cert</dt> 
<dd>contains a certificate list (path) for the specified private key</dd> 
<dt>const gnutls_datum_t * key</dt> 
<dd>is the private key, or <b>NULL</b></dd> 
<dt>gnutls_x509_crt_fmt_t type</dt> 
<dd>is PEM or DER</dd> 
<dt>const char * pass</dt> 
<dd>is the key's password</dd> 
<dt>unsigned int flags</dt> 
<dd>an ORed sequence of gnutls_pkcs_encrypt_flags_t</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a certificate/private key pair in the gnutls_certificate_credentials_t type. This function may be called more than once, in case multiple keys/certificates exist for the server.</p>
<p>Note that the keyUsage (2.5.29.15) PKIX extension in X.509 certificates is supported. This means that certificates intended for signing cannot be used for ciphersuites that require encryption.</p>
<p>If the certificate and the private key are given in PEM encoding then the strings that hold their values must be null terminated.</p>
<p>The <i>key</i> may be <b>NULL</b> if you are using a sign callback, see <b>gnutls_sign_callback_set()</b>.</p>
<p>Note that, this function by default returns zero on success and a negative value on error. Since 3.5.6, when the flag <b>GNUTLS_CERTIFICATE_API_V2</b> is set using <b>gnutls_certificate_set_flags()</b> it returns an index (greater or equal to zero). That index can be used to other functions to refer to the added key-pair.</p> <h2>RETURNS</h2>
<p>On success this functions returns zero, and otherwise a negative value on error (see above for modifying that behavior).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
