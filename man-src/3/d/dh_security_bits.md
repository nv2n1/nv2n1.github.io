---
title: "DH_security_bits(3)"
name: "dh_security_bits"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dh_security_bits/"
description: "DH_size, DH_bits, DH_security_bits – get Diffie-Hellman prime size and security bits"
---

<p>DH_size, DH_bits, DH_security_bits – get Diffie-Hellman prime size and security bits</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DH_bits(const DH *dh);
 int DH_size(const DH *dh);
 int DH_security_bits(const DH *dh);</code></pre><h2>DESCRIPTION</h2>
<p>The functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_get_bits</b>(3), <b>EVP_PKEY_get_security_bits</b>(3) and <b>EVP_PKEY_get_size</b>(3).</p>
<p><b>DH_bits()</b> returns the number of significant bits.</p>
<p><b>dh</b> and <b>dh-&gt;p</b> must not be <b>NULL</b>.</p>
<p><b>DH_size()</b> returns the Diffie-Hellman prime size in bytes. It can be used to determine how much memory must be allocated for the shared secret computed by <b><a href="/docs/linux/man/3-dh_compute_key/">DH_compute_key</a></b>(3).</p>
<p><b>DH_security_bits()</b> returns the number of security bits of the given <b>dh</b> key. See <b>BN_security_bits</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>DH_bits()</b> returns the number of bits in the key, or -1 if <b>dh</b> doesn't hold any key parameters.</p>
<p><b>DH_size()</b> returns the prime size of Diffie-Hellman in bytes, or -1 if <b>dh</b> doesn't hold any key parameters.</p>
<p><b>DH_security_bits()</b> returns the number of security bits, or -1 if <b>dh</b> doesn't hold any key parameters.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_get_bits</b>(3), <b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b><a href="/docs/linux/man/3-dh_generate_key/">DH_generate_key</a></b>(3), <b>BN_num_bits</b>(3)</p> <h2>HISTORY</h2>
<p>All functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
