---
title: "RSA_security_bits(3)"
name: "rsa_security_bits"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_security_bits/"
description: "RSA_size, RSA_bits, RSA_security_bits – get RSA modulus size or security bits"
---

<p>RSA_size, RSA_bits, RSA_security_bits – get RSA modulus size or security bits</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;
 int RSA_bits(const RSA *rsa);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_size(const RSA *rsa);
 int RSA_security_bits(const RSA *rsa);</code></pre><h2>DESCRIPTION</h2>
<p><b>RSA_bits()</b> returns the number of significant bits.</p>
<p><b>rsa</b> and <b>rsa-&gt;n</b> must not be <b>NULL</b>.</p>
<p>The remaining functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_get_size</b>(3), <b>EVP_PKEY_get_bits</b>(3) and <b>EVP_PKEY_get_security_bits</b>(3).</p>
<p><b>RSA_size()</b> returns the RSA modulus size in bytes. It can be used to determine how much memory must be allocated for an RSA encrypted value.</p>
<p><b>RSA_security_bits()</b> returns the number of security bits of the given <b>rsa</b> key. See <b>BN_security_bits</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>RSA_bits()</b> returns the number of bits in the key.</p>
<p><b>RSA_size()</b> returns the size of modulus in bytes.</p>
<p><b>RSA_security_bits()</b> returns the number of security bits.</p> <h2>SEE ALSO</h2>
<p><b>BN_num_bits</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>RSA_size()</b> and <b>RSA_security_bits()</b> functions were deprecated in OpenSSL 3.0.</p>
<p>The <b>RSA_bits()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
