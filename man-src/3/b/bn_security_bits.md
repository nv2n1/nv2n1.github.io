---
title: "BN_security_bits(3)"
name: "bn_security_bits"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_security_bits/"
description: "BN_security_bits – returns bits of security based on given numbers"
---

<p>BN_security_bits – returns bits of security based on given numbers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_security_bits(int L, int N);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_security_bits()</b> returns the number of bits of security provided by a specific algorithm and a particular key size. The bits of security is defined in NIST SP800-57. Currently, <b>BN_security_bits()</b> support two types of asymmetric algorithms: the FFC (Finite Field Cryptography) and IFC (Integer Factorization Cryptography). For FFC, e.g., DSA and DH, both parameters <b>L</b> and <b>N</b> are used to decide the bits of security, where <b>L</b> is the size of the public key and <b>N</b> is the size of the private key. For IFC, e.g., RSA, only <b>L</b> is used and it's commonly considered to be the key size (modulus).</p> <h2>RETURN VALUES</h2>
<p>Number of security bits.</p> <h2>NOTES</h2>
<p>ECC (Elliptic Curve Cryptography) is not covered by the <b>BN_security_bits()</b> function. The symmetric algorithms are not covered neither.</p> <h2>SEE ALSO</h2>
<p><b>DH_security_bits</b>(3), <b>DSA_security_bits</b>(3), <b>RSA_security_bits</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>BN_security_bits()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2019 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
