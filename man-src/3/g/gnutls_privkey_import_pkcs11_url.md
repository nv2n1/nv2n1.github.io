---

title: "gnutls_privkey_import_pkcs11_url(3)"
name: "gnutls_privkey_import_pkcs11_url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_import_pkcs11_url/"
description: "gnutls_privkey_import_pkcs11_url – API function"
---

<p>gnutls_privkey_import_pkcs11_url – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_import_pkcs11_url(gnutls_privkey_t key, const char * url);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t key</dt> 
<dd>A key of type <b>gnutls_pubkey_t</b></dd> 
<dt>const char * url</dt> 
<dd>A PKCS 11 url</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will import a PKCS 11 private key to a <b>gnutls_privkey_t</b> type.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
