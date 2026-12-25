---
title: "openssl_add_all_algorithms(3)"
name: "openssl_add_all_algorithms"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_add_all_algorithms/"
description: "OpenSSL_add_all_algorithms, OpenSSL_add_all_ciphers, OpenSSL_add_all_digests, EVP_cleanup – add algorithms to internal table"
---

<p>OpenSSL_add_all_algorithms, OpenSSL_add_all_ciphers, OpenSSL_add_all_digests, EVP_cleanup – add algorithms to internal table</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void OpenSSL_add_all_algorithms(void);
 void OpenSSL_add_all_ciphers(void);
 void OpenSSL_add_all_digests(void);
 void EVP_cleanup(void);</code></pre><h2>DESCRIPTION</h2>
<p>OpenSSL keeps an internal table of digest algorithms and ciphers. It uses this table to lookup ciphers via functions such as <b>EVP_get_cipher_byname()</b>.</p>
<p><b>OpenSSL_add_all_digests()</b> adds all digest algorithms to the table.</p>
<p><b>OpenSSL_add_all_algorithms()</b> adds all algorithms to the table (digests and ciphers).</p>
<p><b>OpenSSL_add_all_ciphers()</b> adds all encryption algorithms to the table including password based encryption algorithms.</p>
<p>In versions prior to 1.1.0 <b>EVP_cleanup()</b> removed all ciphers and digests from the table. It no longer has any effect in OpenSSL 1.1.0.</p> <h2>RETURN VALUES</h2>
<p>None of the functions return a value.</p> <h2>SEE ALSO</h2>
<p><b>evp</b>(7), <b>EVP_DigestInit</b>(3), <b>EVP_EncryptInit</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>OpenSSL_add_all_algorithms()</b>, <b>OpenSSL_add_all_ciphers()</b>, <b>OpenSSL_add_all_digests()</b>, and <b>EVP_cleanup()</b>, functions were deprecated in OpenSSL 1.1.0 by <b>OPENSSL_init_crypto()</b> and should not be used.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
