---
title: "RSA_generate_multi_prime_key(3)"
name: "rsa_generate_multi_prime_key"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_generate_multi_prime_key/"
description: "EVP_RSA_gen, RSA_generate_key_ex, RSA_generate_key, RSA_generate_multi_prime_key – generate RSA key pair"
---

<p>EVP_RSA_gen, RSA_generate_key_ex, RSA_generate_key, RSA_generate_multi_prime_key – generate RSA key pair</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;
 EVP_PKEY *EVP_RSA_gen(unsigned int bits);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_generate_key_ex(RSA *rsa, int bits, BIGNUM *e, BN_GENCB *cb);
 int RSA_generate_multi_prime_key(RSA *rsa, int bits, int primes, BIGNUM *e, BN_GENCB *cb);</code></pre><p>The following function has been deprecated since OpenSSL 0.9.8, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> RSA *RSA_generate_key(int bits, unsigned long e,
                       void (*callback)(int, int, void *), void *cb_arg);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_RSA_gen()</b> generates a new RSA key pair with modulus size <i>bits</i>.</p>
<p>All of the functions described below are deprecated. Applications should instead use <b>EVP_RSA_gen()</b>, <b>EVP_PKEY_Q_keygen</b>(3), or <b>EVP_PKEY_keygen_init</b>(3) and <b>EVP_PKEY_keygen</b>(3).</p>
<p><b>RSA_generate_key_ex()</b> generates a 2-prime RSA key pair and stores it in the <b>RSA</b> structure provided in <i>rsa</i>.</p>
<p><b>RSA_generate_multi_prime_key()</b> generates a multi-prime RSA key pair and stores it in the <b>RSA</b> structure provided in <i>rsa</i>. The number of primes is given by the <i>primes</i> parameter. If the automatic seeding or reseeding of the OpenSSL CSPRNG fails due to external circumstances (see <b>RAND</b>(7)), the operation will fail.</p>
<p>The modulus size will be of length <i>bits</i>, the number of primes to form the modulus will be <i>primes</i>, and the public exponent will be <i>e</i>. Key sizes with <i>num</i> &lt; 1024 should be considered insecure. The exponent is an odd number, typically 3, 17 or 65537.</p>
<p>In order to maintain adequate security level, the maximum number of permitted <i>primes</i> depends on modulus bit length:</p>

<pre>   &lt;1024 | &gt;=1024 | &gt;=4096 | &gt;=8192
   ------+--------+--------+-------
     2   |   3    |   4    |   5
</pre>
<p>A callback function may be used to provide feedback about the progress of the key generation. If <i>cb</i> is not NULL, it will be called as follows using the <b>BN_GENCB_call()</b> function described on the <b>BN_generate_prime</b>(3) page.</p>
<p><b>RSA_generate_key()</b> is similar to <b>RSA_generate_key_ex()</b> but expects an old-style callback function; see <b>BN_generate_prime</b>(3) for information on the old-style callback.</p>
<ul> <li>While a random prime number is generated, it is called as described in <b>BN_generate_prime</b>(3).</li> <li>When the n-th randomly generated prime is rejected as not suitable for the key, <i>BN_GENCB_call(cb, 2, n)</i> is called.</li> <li>When a random p has been found with p-1 relatively prime to <i>e</i>, it is called as <i>BN_GENCB_call(cb, 3, 0)</i>.</li>
</ul>
<p>The process is then repeated for prime q and other primes (if any) with <i>BN_GENCB_call(cb, 3, i)</i> where <i>i</i> indicates the i-th prime.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_RSA_gen()</b> returns an <i>EVP_PKEY</i> or NULL on failure.</p>
<p><b>RSA_generate_multi_prime_key()</b> returns 1 on success or 0 on error. <b>RSA_generate_key_ex()</b> returns 1 on success or 0 on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p>
<p><b>RSA_generate_key()</b> returns a pointer to the RSA structure or NULL if the key generation fails.</p> <h2>BUGS</h2>
<p><i>BN_GENCB_call(cb, 2, x)</i> is used with two different meanings.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_Q_keygen</b>(3) <b>BN_generate_prime</b>(3), <b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RAND</b>(7)</p> <h2>HISTORY</h2>
<p><b>EVP_RSA_gen()</b> was added in OpenSSL 3.0. All other functions described here were deprecated in OpenSSL 3.0. For replacement see <b>EVP_PKEY-RSA</b>(7).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
