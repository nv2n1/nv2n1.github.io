---

title: "gnutls_pkcs12_simple_parse(3)"
name: "gnutls_pkcs12_simple_parse"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs12_simple_parse/"
description: "gnutls_pkcs12_simple_parse – API function"
---

<p>gnutls_pkcs12_simple_parse – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs12.h&gt;
int gnutls_pkcs12_simple_parse(gnutls_pkcs12_t p12, const char * password, gnutls_x509_privkey_t * key, gnutls_x509_crt_t ** chain, unsigned int * chain_len, gnutls_x509_crt_t ** extra_certs, unsigned int * extra_certs_len, gnutls_x509_crl_t * crl, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs12_t p12</dt> 
<dd>A pkcs12 type</dd> 
<dt>const char * password</dt> 
<dd>optional password used to decrypt the structure, bags and keys.</dd> 
<dt>gnutls_x509_privkey_t * key</dt> 
<dd>a structure to store the parsed private key.</dd> 
<dt>gnutls_x509_crt_t ** chain</dt> 
<dd>the corresponding to key certificate chain (may be <b>NULL</b>)</dd> 
<dt>unsigned int * chain_len</dt> 
<dd>will be updated with the number of additional (may be <b>NULL</b>)</dd> 
<dt>gnutls_x509_crt_t ** extra_certs</dt> 
<dd>optional pointer to receive an array of additional certificates found in the PKCS12 structure (may be <b>NULL</b>).</dd> 
<dt>unsigned int * extra_certs_len</dt> 
<dd>will be updated with the number of additional certs (may be <b>NULL</b>).</dd> 
<dt>gnutls_x509_crl_t * crl</dt> 
<dd>an optional structure to store the parsed CRL (may be <b>NULL</b>).</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero or one of GNUTLS_PKCS12_SP_*</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function parses a PKCS12 structure in <i>pkcs12</i> and extracts the private key, the corresponding certificate chain, any additional certificates and a CRL. The structures in <i>key</i> , <i>chain</i> <i>crl</i> , and <i>extra_certs</i> must not be initialized.</p>
<p>The <i>extra_certs</i> and <i>extra_certs_len</i> parameters are optional and both may be set to <b>NULL</b>. If either is non-<b>NULL</b>, then both must be set. The value for <i>extra_certs</i> is allocated using <b>gnutls_malloc()</b>.</p>
<p>Encrypted PKCS12 bags and PKCS8 private keys are supported, but only with password based security and the same password for all operations.</p>
<p>Note that a PKCS12 structure may contain many keys and/or certificates, and there is no way to identify which key/certificate pair you want. For this reason this function is useful for PKCS12 files that contain only one key/certificate pair and/or one CRL.</p>
<p>If the provided structure has encrypted fields but no password is provided then this function returns <b>GNUTLS_E_DECRYPTION_FAILED</b>.</p>
<p>Note that normally the chain constructed does not include self signed certificates, to comply with TLS' requirements. If, however, the flag <b>GNUTLS_PKCS12_SP_INCLUDE_SELF_SIGNED</b> is specified then self signed certificates will be included in the chain.</p>
<p>Prior to using this function the PKCS <b>12</b> structure integrity must be verified using <b>gnutls_pkcs12_verify_mac()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
