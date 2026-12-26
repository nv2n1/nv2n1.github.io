---

title: "gnutls_x509_ext_import_key_usage(3)"
name: "gnutls_x509_ext_import_key_usage"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ext_import_key_usage/"
description: "gnutls_x509_ext_import_key_usage – API function"
---

<p>gnutls_x509_ext_import_key_usage – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ext_import_key_usage(const gnutls_datum_t * ext, unsigned int * key_usage);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * ext</dt> 
<dd>the DER encoded extension data</dd> 
<dt>unsigned int * key_usage</dt> 
<dd>where the key usage bits will be stored</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return certificate's key usage, by reading the DER data of the keyUsage X.509 extension (2.5.29.15). The key usage value will ORed values of the: <b>GNUTLS_KEY_DIGITAL_SIGNATURE</b>, <b>GNUTLS_KEY_NON_REPUDIATION</b>, <b>GNUTLS_KEY_KEY_ENCIPHERMENT</b>, <b>GNUTLS_KEY_DATA_ENCIPHERMENT</b>, <b>GNUTLS_KEY_KEY_AGREEMENT</b>, <b>GNUTLS_KEY_KEY_CERT_SIGN</b>, <b>GNUTLS_KEY_CRL_SIGN</b>, <b>GNUTLS_KEY_ENCIPHER_ONLY</b>, <b>GNUTLS_KEY_DECIPHER_ONLY</b>.</p> <h2>RETURNS</h2>
<p>the certificate key usage, or a negative error code in case of parsing error. If the certificate does not contain the keyUsage extension <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
