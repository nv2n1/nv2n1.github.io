---

title: "gnutls_privkey_init(3)"
name: "gnutls_privkey_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_init/"
description: "gnutls_privkey_init – API function"
---

<p>gnutls_privkey_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_init(gnutls_privkey_t * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t * key</dt> 
<dd>A pointer to the type to be initialized</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will initialize a private key object. The object can be used to generate, import, and perform cryptographic operations on the associated private key.</p>
<p>Note that when the underlying private key is a PKCS<b>11</b> key (i.e., when imported with a PKCS<b>11</b> URI), the limitations of <b>gnutls_pkcs11_privkey_init()</b> apply to this object as well. In versions of GnuTLS later than 3.5.11 the object is protected using locks and a single <b>gnutls_privkey_t</b> can be re-used by many threads. However, for performance it is recommended to utilize one object per key per thread.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
