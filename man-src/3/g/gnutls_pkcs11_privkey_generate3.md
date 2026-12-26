---

title: "gnutls_pkcs11_privkey_generate3(3)"
name: "gnutls_pkcs11_privkey_generate3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_privkey_generate3/"
description: "gnutls_pkcs11_privkey_generate3 – API function"
---

<p>gnutls_pkcs11_privkey_generate3 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_privkey_generate3(const char * url, gnutls_pk_algorithm_t pk, unsigned int bits, const char * label, const gnutls_datum_t * cid, gnutls_x509_crt_fmt_t fmt, gnutls_datum_t * pubkey, unsigned int key_usage, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * url</dt> 
<dd>a token URL</dd> 
<dt>gnutls_pk_algorithm_t pk</dt> 
<dd>the public key algorithm</dd> 
<dt>unsigned int bits</dt> 
<dd>the security bits</dd> 
<dt>const char * label</dt> 
<dd>a label</dd> 
<dt>const gnutls_datum_t * cid</dt> 
<dd>The CKA_ID to use for the new object</dd> 
<dt>gnutls_x509_crt_fmt_t fmt</dt> 
<dd>the format of output params. PEM or DER</dd> 
<dt>gnutls_datum_t * pubkey</dt> 
<dd>will hold the public key (may be <b>NULL</b>)</dd> 
<dt>unsigned int key_usage</dt> 
<dd>One of GNUTLS_KEY_*</dd> 
<dt>unsigned int flags</dt> 
<dd>zero or an OR'ed sequence of <b>GNUTLS_PKCS11_OBJ_FLAGs</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will generate a private key in the specified by the <i>url</i> token. The private key will be generate within the token and will not be exportable. This function will store the DER-encoded public key in the SubjectPublicKeyInfo format in <i>pubkey</i> . The <i>pubkey</i> should be deinitialized using <b>gnutls_free()</b>.</p>
<p>Note that when generating an elliptic curve key, the curve can be substituted in the place of the bits parameter using the <b>GNUTLS_CURVE_TO_BITS()</b> macro.</p>
<p>Since 3.6.3 the objects are marked as sensitive by default unless <b>GNUTLS_PKCS11_OBJ_FLAG_MARK_NOT_SENSITIVE</b> is specified.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
