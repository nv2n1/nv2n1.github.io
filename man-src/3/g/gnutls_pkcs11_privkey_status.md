---

title: "gnutls_pkcs11_privkey_status(3)"
name: "gnutls_pkcs11_privkey_status"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_privkey_status/"
description: "gnutls_pkcs11_privkey_status – API function"
---

<p>gnutls_pkcs11_privkey_status – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
unsigned gnutls_pkcs11_privkey_status(gnutls_pkcs11_privkey_t key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_privkey_t key</dt> 
<dd>Holds the key</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Checks the status of the private key token.</p> <h2>RETURNS</h2>
<p>this function will return non-zero if the token holding the private key is still available (inserted), and zero otherwise.</p> <h2>SINCE</h2>
<p>3.1.9</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
