---

title: "gnutls_x509_privkey_import2(3)"
name: "gnutls_x509_privkey_import2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_import2/"
description: "gnutls_x509_privkey_import2 – API function"
---

<p>gnutls_x509_privkey_import2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_import2(gnutls_x509_privkey_t key, const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format, const char * password, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>The data to store the parsed key</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The DER or PEM encoded key.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of DER or PEM</dd> 
<dt>const char * password</dt> 
<dd>A password (optional)</dd> 
<dt>unsigned int flags</dt> 
<dd>an ORed sequence of gnutls_pkcs_encrypt_flags_t</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will import the given DER or PEM encoded key, to the native <b>gnutls_x509_privkey_t</b> format, irrespective of the input format. The input format is auto-detected.</p>
<p>The supported formats are basic unencrypted key, PKCS8, PKCS12, and the openssl format.</p>
<p>If the provided key is encrypted but no password was given, then <b>GNUTLS_E_DECRYPTION_FAILED</b> is returned. Since GnuTLS 3.4.0 this function will utilize the PIN callbacks if any.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
