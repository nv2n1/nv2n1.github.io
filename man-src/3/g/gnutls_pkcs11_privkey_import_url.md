---

title: "gnutls_pkcs11_privkey_import_url(3)"
name: "gnutls_pkcs11_privkey_import_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_privkey_import_url/"
description: "gnutls_pkcs11_privkey_import_url – API function"
---

<p>gnutls_pkcs11_privkey_import_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_privkey_import_url(gnutls_pkcs11_privkey_t pkey, const char * url, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_privkey_t pkey</dt> 
<dd>The private key</dd> 
<dt>const char * url</dt> 
<dd>a PKCS 11 url identifying the key</dd> 
<dt>unsigned int flags</dt> 
<dd>Or sequence of GNUTLS_PKCS11_OBJ_* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will &quot;import&quot; a PKCS 11 URL identifying a private key to the <b>gnutls_pkcs11_privkey_t</b> type. In reality since in most cases keys cannot be exported, the private key structure is being associated with the available operations on the token.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
