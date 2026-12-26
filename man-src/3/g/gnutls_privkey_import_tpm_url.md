---

title: "gnutls_privkey_import_tpm_url(3)"
name: "gnutls_privkey_import_tpm_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_import_tpm_url/"
description: "gnutls_privkey_import_tpm_url – API function"
---

<p>gnutls_privkey_import_tpm_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_import_tpm_url(gnutls_privkey_t pkey, const char * url, const char * srk_password, const char * key_password, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t pkey</dt> 
<dd>The private key</dd> 
<dt>const char * url</dt> 
<dd>The URL of the TPM key to be imported</dd> 
<dt>const char * srk_password</dt> 
<dd>The password for the SRK key (optional)</dd> 
<dt>const char * key_password</dt> 
<dd>A password for the key (optional)</dd> 
<dt>unsigned int flags</dt> 
<dd>One of the GNUTLS_PRIVKEY_* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will import the given private key to the abstract <b>gnutls_privkey_t</b> type.</p>
<p>Note that unless <b>GNUTLS_PRIVKEY_DISABLE_CALLBACKS</b> is specified, if incorrect (or NULL) passwords are given the PKCS11 callback functions will be used to obtain the correct passwords. Otherwise if the SRK password is wrong <b>GNUTLS_E_TPM_SRK_PASSWORD_ERROR</b> is returned and if the key password is wrong or not provided then <b>GNUTLS_E_TPM_KEY_PASSWORD_ERROR</b> is returned.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
