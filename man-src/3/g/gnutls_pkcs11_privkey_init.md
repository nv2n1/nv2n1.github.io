---

title: "gnutls_pkcs11_privkey_init(3)"
name: "gnutls_pkcs11_privkey_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_privkey_init/"
description: "gnutls_pkcs11_privkey_init – API function"
---

<p>gnutls_pkcs11_privkey_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_privkey_init(gnutls_pkcs11_privkey_t * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_privkey_t * key</dt> 
<dd>A pointer to the type to be initialized</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will initialize an private key structure. This structure can be used for accessing an underlying PKCS<b>11</b> object.</p>
<p>In versions of GnuTLS later than 3.5.11 the object is protected using locks and a single <b>gnutls_pkcs11_privkey_t</b> can be re-used by many threads. However, for performance it is recommended to utilize one object per key per thread.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
