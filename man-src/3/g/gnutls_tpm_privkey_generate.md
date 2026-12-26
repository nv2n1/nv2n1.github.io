---

title: "gnutls_tpm_privkey_generate(3)"
name: "gnutls_tpm_privkey_generate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_tpm_privkey_generate/"
description: "gnutls_tpm_privkey_generate – API function"
---

<p>gnutls_tpm_privkey_generate – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/tpm.h&gt;
int gnutls_tpm_privkey_generate(gnutls_pk_algorithm_t pk, unsigned int bits, const char * srk_password, const char * key_password, gnutls_tpmkey_fmt_t format, gnutls_x509_crt_fmt_t pub_format, gnutls_datum_t * privkey, gnutls_datum_t * pubkey, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pk_algorithm_t pk</dt> 
<dd>the public key algorithm</dd> 
<dt>unsigned int bits</dt> 
<dd>the security bits</dd> 
<dt>const char * srk_password</dt> 
<dd>a password to protect the exported key (optional)</dd> 
<dt>const char * key_password</dt> 
<dd>the password for the TPM (optional)</dd> 
<dt>gnutls_tpmkey_fmt_t format</dt> 
<dd>the format of the private key</dd> 
<dt>gnutls_x509_crt_fmt_t pub_format</dt> 
<dd>the format of the public key</dd> 
<dt>gnutls_datum_t * privkey</dt> 
<dd>the generated key</dd> 
<dt>gnutls_datum_t * pubkey</dt> 
<dd>the corresponding public key (may be null)</dd> 
<dt>unsigned int flags</dt> 
<dd>should be a list of GNUTLS_TPM_* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will generate a private key in the TPM chip. The private key will be generated within the chip and will be exported in a wrapped with TPM's master key form. Furthermore the wrapped key can be protected with the provided <i>password</i> .</p>
<p>Note that bits in TPM is quantized value. If the input value is not one of the allowed values, then it will be quantized to one of 512, 1024, 2048, 4096, 8192 and 16384.</p>
<p>Allowed flags are:</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
