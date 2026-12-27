---
title: "DSA_generate_parameters_ex(3)"
name: "dsa_generate_parameters_ex"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_generate_parameters_ex/"
description: "DSA_generate_parameters_ex, DSA_generate_parameters – generate DSA parameters"
---

<p>DSA_generate_parameters_ex, DSA_generate_parameters – generate DSA parameters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int DSA_generate_parameters_ex(DSA *dsa, int bits,
                                const unsigned char *seed, int seed_len,
                                int *counter_ret, unsigned long *h_ret,
                                BN_GENCB *cb);</code></pre><p>The following functions have been deprecated since OpenSSL 0.9.8, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> DSA *DSA_generate_parameters(int bits, unsigned char *seed, int seed_len,
                              int *counter_ret, unsigned long *h_ret,
                              void (*callback)(int, int, void *), void *cb_arg);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_paramgen_init</b>(3) and <b>EVP_PKEY_keygen</b>(3) as described in <b>EVP_PKEY-DSA</b>(7).</p>
<p><b>DSA_generate_parameters_ex()</b> generates primes p and q and a generator g for use in the DSA and stores the result in <b>dsa</b>.</p>
<p><b>bits</b> is the length of the prime p to be generated. For lengths under 2048 bits, the length of q is 160 bits; for lengths greater than or equal to 2048 bits, the length of q is set to 256 bits.</p>
<p>If <b>seed</b> is NULL, the primes will be generated at random. If <b>seed_len</b> is less than the length of q, an error is returned.</p>
<p><b>DSA_generate_parameters_ex()</b> places the iteration count in *<b>counter_ret</b> and a counter used for finding a generator in *<b>h_ret</b>, unless these are <b>NULL</b>.</p>
<p>A callback function may be used to provide feedback about the progress of the key generation. If <b>cb</b> is not <b>NULL</b>, it will be called as shown below. For information on the BN_GENCB structure and the BN_GENCB_call function discussed below, refer to <b>BN_generate_prime</b>(3).</p>
<p><b>DSA_generate_parameters()</b> is similar to <b>DSA_generate_parameters_ex()</b> but expects an old-style callback function; see <b>BN_generate_prime</b>(3) for information on the old-style callback.</p>
<ul> <li>When a candidate for q is generated, <b>BN_GENCB_call(cb, 0, m++)</b> is called (m is 0 for the first candidate).</li> <li>When a candidate for q has passed a test by trial division, <b>BN_GENCB_call(cb, 1, -1)</b> is called. While a candidate for q is tested by Miller-Rabin primality tests, <b>BN_GENCB_call(cb, 1, i)</b> is called in the outer loop (once for each witness that confirms that the candidate may be prime); i is the loop counter (starting at 0).</li> <li>When a prime q has been found, <b>BN_GENCB_call(cb, 2, 0)</b> and <b>BN_GENCB_call(cb, 3, 0)</b> are called.</li> <li>Before a candidate for p (other than the first) is generated and tested, <b>BN_GENCB_call(cb, 0, counter)</b> is called.</li> <li>When a candidate for p has passed the test by trial division, <b>BN_GENCB_call(cb, 1, -1)</b> is called. While it is tested by the Miller-Rabin primality test, <b>BN_GENCB_call(cb, 1, i)</b> is called in the outer loop (once for each witness that confirms that the candidate may be prime). i is the loop counter (starting at 0).</li> <li>When p has been found, <b>BN_GENCB_call(cb, 2, 1)</b> is called.</li> <li>When the generator has been found, <b>BN_GENCB_call(cb, 3, 1)</b> is called.</li>
</ul> <h2>RETURN VALUES</h2>
<p><b>DSA_generate_parameters_ex()</b> returns a 1 on success, or 0 otherwise. The error codes can be obtained by <b>ERR_get_error</b>(3).</p>
<p><b>DSA_generate_parameters()</b> returns a pointer to the DSA structure or <b>NULL</b> if the parameter generation fails.</p> <h2>BUGS</h2>
<p>Seed lengths greater than 20 are not supported.</p> <h2>SEE ALSO</h2>
<p><b>DSA_new</b>(3), <b>ERR_get_error</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>DSA_free</b>(3), <b>BN_generate_prime</b>(3)</p> <h2>HISTORY</h2>
<p><b>DSA_generate_parameters_ex()</b> was deprecated in OpenSSL 3.0.</p>
<p><b>DSA_generate_parameters()</b> was deprecated in OpenSSL 0.9.8; use <b>DSA_generate_parameters_ex()</b> instead.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
