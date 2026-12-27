---
title: "gnutls_certificate_set_rawpk_key_file(3)"
name: "gnutls_certificate_set_rawpk_key_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_rawpk_key_file/"
description: "gnutls_certificate_set_rawpk_key_file – API function"
---

<p>gnutls_certificate_set_rawpk_key_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_rawpk_key_file(gnutls_certificate_credentials_t cred, const char * rawpkfile, const char * privkeyfile, gnutls_x509_crt_fmt_t format, const char * pass, unsigned int key_usage, const char ** names, unsigned int names_length, unsigned int privkey_flags, unsigned int pkcs11_flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t cred</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>const char * rawpkfile</dt> 
<dd>contains a raw public key in PKIX.SubjectPublicKeyInfo format.</dd> 
<dt>const char * privkeyfile</dt> 
<dd>contains a file path to a private key.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>encoding of the keys. DER or PEM.</dd> 
<dt>const char * pass</dt> 
<dd>an optional password to unlock the private key privkeyfile.</dd> 
<dt>unsigned int key_usage</dt> 
<dd>an ORed sequence of <b>GNUTLS_KEY_</b>* flags.</dd> 
<dt>const char ** names</dt> 
<dd>is an array of DNS names belonging to the public-key (NULL if none).</dd> 
<dt>unsigned int names_length</dt> 
<dd>holds the length of the names list.</dd> 
<dt>unsigned int privkey_flags</dt> 
<dd>an ORed sequence of <b>gnutls_pkcs_encrypt_flags_t</b>. These apply to the private key pkey.</dd> 
<dt>unsigned int pkcs11_flags</dt> 
<dd>one of gnutls_pkcs11_obj_flags. These apply to URLs.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a public/private keypair read from file in the <b>gnutls_certificate_credentials_t</b> type to be used for authentication and/or encryption. <i>spki</i> and <i>privkey</i> should match otherwise set signatures cannot be validated. In case of no match this function returns <b>GNUTLS_E_CERTIFICATE_KEY_MISMATCH</b>. This function should be called once for the client because there is currently no mechanism to determine which raw public-key to select for the peer when there are multiple present. Multiple raw public keys for the server can be distinghuished by setting the <i>names</i> .</p>
<p>Note here that <i>spki</i> is a raw public-key as defined in RFC7250. It means that there is no surrounding certificate that holds the public key and that there is therefore no direct mechanism to prove the authenticity of this key. The keypair can be used during a TLS handshake but its authenticity should be established via a different mechanism (e.g. TOFU or known fingerprint).</p>
<p>The supported formats are basic unencrypted key, PKCS8, PKCS12, and the openssl format and will be autodetected.</p>
<p>If the raw public-key and the private key are given in PEM encoding then the strings that hold their values must be null terminated.</p>
<p>Key usage (as defined by X.509 extension (2.5.29.15)) can be explicitly set because there is no certificate structure around the key to define this value. See for more info <b>gnutls_x509_crt_get_key_usage()</b>.</p>
<p>Note that, this function by default returns zero on success and a negative value on error. Since 3.5.6, when the flag <b>GNUTLS_CERTIFICATE_API_V2</b> is set using <b>gnutls_certificate_set_flags()</b> it returns an index (greater or equal to zero). That index can be used in other functions to refer to the added key-pair.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, in case the key pair does not match <b>GNUTLS_E_CERTIFICATE_KEY_MISMATCH</b> is returned, in other erroneous cases a different negative error code is returned.</p> <h2>SINCE</h2>
<p>3.6.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
