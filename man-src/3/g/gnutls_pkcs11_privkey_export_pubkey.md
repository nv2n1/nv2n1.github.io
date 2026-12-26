---

title: "gnutls_pkcs11_privkey_export_pubkey(3)"
name: "gnutls_pkcs11_privkey_export_pubkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_privkey_export_pubkey/"
description: "gnutls_pkcs11_privkey_export_pubkey – API function"
---

<p>gnutls_pkcs11_privkey_export_pubkey – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_privkey_export_pubkey(gnutls_pkcs11_privkey_t pkey, gnutls_x509_crt_fmt_t fmt, gnutls_datum_t * data, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_privkey_t pkey</dt> 
<dd>The private key</dd> 
<dt>gnutls_x509_crt_fmt_t fmt</dt> 
<dd>the format of output params. PEM or DER.</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>will hold the public key</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will extract the public key (modulus and public exponent) from the private key specified by the <i>url</i> private key. This public key will be stored in <i>pubkey</i> in the format specified by <i>fmt</i> . <i>pubkey</i> should be deinitialized using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.3.7</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
