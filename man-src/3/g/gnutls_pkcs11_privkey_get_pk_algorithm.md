---

title: "gnutls_pkcs11_privkey_get_pk_algorithm(3)"
name: "gnutls_pkcs11_privkey_get_pk_algorithm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_privkey_get_pk_algorithm/"
description: "gnutls_pkcs11_privkey_get_pk_algorithm – API function"
---

<p>gnutls_pkcs11_privkey_get_pk_algorithm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_privkey_get_pk_algorithm(gnutls_pkcs11_privkey_t key, unsigned int * bits);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_privkey_t key</dt> 
<dd>should contain a <b>gnutls_pkcs11_privkey_t</b> type</dd> 
<dt>unsigned int * bits</dt> 
<dd>if bits is non null it will hold the size of the parameters' in bits</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the public key algorithm of a private key.</p> <h2>RETURNS</h2>
<p>a member of the <b>gnutls_pk_algorithm_t</b> enumeration on success, or a negative error code on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
