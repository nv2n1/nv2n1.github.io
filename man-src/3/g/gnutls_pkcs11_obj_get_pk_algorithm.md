---
title: "gnutls_pkcs11_obj_get_pk_algorithm(3)"
name: "gnutls_pkcs11_obj_get_pk_algorithm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_obj_get_pk_algorithm/"
description: "gnutls_pkcs11_obj_get_pk_algorithm – API function"
---

<p>gnutls_pkcs11_obj_get_pk_algorithm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
int gnutls_pkcs11_obj_get_pk_algorithm(gnutls_pkcs11_obj_t obj, unsigned int * bits);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs11_obj_t obj</dt> 
<dd>The pkcs11 object</dd> 
<dt>unsigned int * bits</dt> 
<dd>Will hold the rsa/dsa bit count or the ecc curve This function given a pkcs11 object with privkey_type initialized, will return the algorithm type on success , and will store the number of bits if the algo type is <b>GNUTLS_PK_RSA</b> or <b>GNUTLS_PK_DSA</b>, or the curve if the algo type is <b>GNUTLS_PK_ECDSA</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The return value needs to be checked to determine if bits represents the ecc curve or the number of bits.</p> <h2>RETURNS</h2>
<p>The private key algorithm associated with the object on success or a an error code otherwise.</p> <h2>SINCE</h2>
<p>3.8.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
