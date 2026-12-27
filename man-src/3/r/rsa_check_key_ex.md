---
title: "RSA_check_key_ex(3)"
name: "rsa_check_key_ex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_check_key_ex/"
description: "RSA_check_key_ex, RSA_check_key – validate private RSA keys"
---

<p>RSA_check_key_ex, RSA_check_key – validate private RSA keys</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_check_key_ex(const RSA *rsa, BN_GENCB *cb);
 int RSA_check_key(const RSA *rsa);</code></pre><h2>DESCRIPTION</h2>
<p>Both of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_public_check</b>(3), <b>EVP_PKEY_private_check</b>(3) and <b>EVP_PKEY_pairwise_check</b>(3).</p>
<p><b>RSA_check_key_ex()</b> function validates RSA keys. It checks that <b>p</b> and <b>q</b> are in fact prime, and that <b>n = p*q</b>.</p>
<p>It does not work on RSA public keys that have only the modulus and public exponent elements populated. It also checks that <b>d*e = 1 mod (p-1*q-1)</b>, and that <b>dmp1</b>, <b>dmq1</b> and <b>iqmp</b> are set correctly or are <b>NULL</b>. It performs integrity checks on all the RSA key material, so the RSA key structure must contain all the private key data too. Therefore, it cannot be used with any arbitrary RSA key object, even if it is otherwise fit for regular RSA operation.</p>
<p>The <b>cb</b> parameter is a callback that will be invoked in the same manner as <b>BN_is_prime_ex</b>(3).</p>
<p><b>RSA_check_key()</b> is equivalent to <b>RSA_check_key_ex()</b> with a NULL <b>cb</b>.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_check_key_ex()</b> and <b>RSA_check_key()</b> return 1 if <b>rsa</b> is a valid RSA key, and 0 otherwise. They return -1 if an error occurs while checking the key.</p>
<p>If the key is invalid or an error occurred, the reason code can be obtained using <b>ERR_get_error</b>(3).</p> <h2>BUGS</h2>
<p>A method of verifying the RSA key using opaque RSA API functions might need to be considered. Right now <b>RSA_check_key()</b> simply uses the RSA structure elements directly, bypassing the RSA_METHOD table altogether (and completely violating encapsulation and object-orientation in the process). The best fix will probably be to introduce a &quot;<b>check_key()</b>&quot; handler to the RSA_METHOD function table so that alternative implementations can also provide their own verifiers.</p> <h2>SEE ALSO</h2>
<p><b>BN_is_prime_ex</b>(3), <b>ERR_get_error</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p>
<p><b>RSA_check_key_ex()</b> appeared after OpenSSL 1.0.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
