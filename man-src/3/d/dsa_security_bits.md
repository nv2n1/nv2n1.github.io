---
title: "DSA_security_bits(3)"
name: "dsa_security_bits"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_security_bits/"
description: "DSA_size, DSA_bits, DSA_security_bits – get DSA signature size, key bits or security bits"
---

<p>DSA_size, DSA_bits, DSA_security_bits – get DSA signature size, key bits or security bits</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DSA_bits(const DSA *dsa);
 int DSA_size(const DSA *dsa);
 int DSA_security_bits(const DSA *dsa);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_get_bits</b>(3), <b>EVP_PKEY_get_security_bits</b>(3) and <b>EVP_PKEY_get_size</b>(3).</p>
<p><b>DSA_bits()</b> returns the number of bits in key <i>dsa</i>: this is the number of bits in the <i>p</i> parameter.</p>
<p><b>DSA_size()</b> returns the maximum size of an ASN.1 encoded DSA signature for key <i>dsa</i> in bytes. It can be used to determine how much memory must be allocated for a DSA signature.</p>
<p><b>DSA_security_bits()</b> returns the number of security bits of the given <i>dsa</i> key. See <b>BN_security_bits</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>DSA_security_bits()</b> returns the number of security bits in the key, or -1 if <i>dsa</i> doesn't hold any key parameters.</p>
<p><b>DSA_bits()</b> returns the number of bits in the key, or -1 if <i>dsa</i> doesn't hold any key parameters.</p>
<p><b>DSA_size()</b> returns the signature size in bytes, or -1 if <i>dsa</i> doesn't hold any key parameters.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_get_bits</b>(3), <b>EVP_PKEY_get_security_bits</b>(3), <b>EVP_PKEY_get_size</b>(3), <b>DSA_new</b>(3), <b>DSA_sign</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
