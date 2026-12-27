---
title: "RSA_get_multi_prime_extra_count(3)"
name: "rsa_get_multi_prime_extra_count"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_get_multi_prime_extra_count/"
description: "RSA_set0_key, RSA_set0_factors, RSA_set0_crt_params, RSA_get0_key, RSA_get0_factors, RSA_get0_crt_params, RSA_get0_n, RSA_get0_e, RSA_get0_d, RSA_get0_p, RSA_get0_q, RSA_get0_dmp1, RSA_get0_dmq1, RSA_get0_iqmp, RSA_get0_pss_params, RSA_clear_flags, RSA_test_flags, RSA_set_flags, RSA_get_multi_prime_extra_count, RSA_get0_multi_prime_factors, RSA_get0_multi_prime_crt_params, RSA_set0_multi_prime_params, RSA_get_version – Routines for getting and setting data in an RSA object"
---

<p>RSA_set0_key, RSA_set0_factors, RSA_set0_crt_params, RSA_get0_key, RSA_get0_factors, RSA_get0_crt_params, RSA_get0_n, RSA_get0_e, RSA_get0_d, RSA_get0_p, RSA_get0_q, RSA_get0_dmp1, RSA_get0_dmq1, RSA_get0_iqmp, RSA_get0_pss_params, RSA_clear_flags, RSA_test_flags, RSA_set_flags, RSA_get_multi_prime_extra_count, RSA_get0_multi_prime_factors, RSA_get0_multi_prime_crt_params, RSA_set0_multi_prime_params, RSA_get_version - Routines for getting and setting data in an RSA object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_set0_key(RSA *r, BIGNUM *n, BIGNUM *e, BIGNUM *d);
 int RSA_set0_factors(RSA *r, BIGNUM *p, BIGNUM *q);
 int RSA_set0_crt_params(RSA *r, BIGNUM *dmp1, BIGNUM *dmq1, BIGNUM *iqmp);
 void RSA_get0_key(const RSA *r,
                   const BIGNUM **n, const BIGNUM **e, const BIGNUM **d);
 void RSA_get0_factors(const RSA *r, const BIGNUM **p, const BIGNUM **q);
 void RSA_get0_crt_params(const RSA *r,
                          const BIGNUM **dmp1, const BIGNUM **dmq1,
                          const BIGNUM **iqmp);
 const BIGNUM *RSA_get0_n(const RSA *d);
 const BIGNUM *RSA_get0_e(const RSA *d);
 const BIGNUM *RSA_get0_d(const RSA *d);
 const BIGNUM *RSA_get0_p(const RSA *d);
 const BIGNUM *RSA_get0_q(const RSA *d);
 const BIGNUM *RSA_get0_dmp1(const RSA *r);
 const BIGNUM *RSA_get0_dmq1(const RSA *r);
 const BIGNUM *RSA_get0_iqmp(const RSA *r);
 const RSA_PSS_PARAMS *RSA_get0_pss_params(const RSA *r);
 void RSA_clear_flags(RSA *r, int flags);
 int RSA_test_flags(const RSA *r, int flags);
 void RSA_set_flags(RSA *r, int flags);
 int RSA_get_multi_prime_extra_count(const RSA *r);
 int RSA_get0_multi_prime_factors(const RSA *r, const BIGNUM *primes[]);
 int RSA_get0_multi_prime_crt_params(const RSA *r, const BIGNUM *exps[],
                                     const BIGNUM *coeffs[]);
 int RSA_set0_multi_prime_params(RSA *r, BIGNUM *primes[], BIGNUM *exps[],
                                BIGNUM *coeffs[], int pnum);
 int RSA_get_version(RSA *r);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_get_bn_param</b>(3) for any methods that return a <b>BIGNUM</b>. Refer to <b>EVP_PKEY-DH</b>(7) for more information.</p>
<p>An RSA object contains the components for the public and private key, <b>n</b>, <b>e</b>, <b>d</b>, <b>p</b>, <b>q</b>, <b>dmp1</b>, <b>dmq1</b> and <b>iqmp</b>. <b>n</b> is the modulus common to both public and private key, <b>e</b> is the public exponent and <b>d</b> is the private exponent. <b>p</b>, <b>q</b>, <b>dmp1</b>, <b>dmq1</b> and <b>iqmp</b> are the factors for the second representation of a private key (see PKCS#1 section 3 Key Types), where <b>p</b> and <b>q</b> are the first and second factor of <b>n</b> and <b>dmp1</b>, <b>dmq1</b> and <b>iqmp</b> are the exponents and coefficient for CRT calculations.</p>
<p>For multi-prime RSA (defined in RFC 8017), there are also one or more 'triplet' in an RSA object. A triplet contains three members, <b>r</b>, <b>d</b> and <b>t</b>. <b>r</b> is the additional prime besides <b>p</b> and <b>q</b>. <b>d</b> and <b>t</b> are the exponent and coefficient for CRT calculations.</p>
<p>The <b>n</b>, <b>e</b> and <b>d</b> parameters can be obtained by calling <b>RSA_get0_key()</b>. If they have not been set yet, then <b>*n</b>, <b>*e</b> and <b>*d</b> will be set to NULL. Otherwise, they are set to pointers to their respective values. These point directly to the internal representations of the values and therefore should not be freed by the caller.</p>
<p>The <b>n</b>, <b>e</b> and <b>d</b> parameter values can be set by calling <b>RSA_set0_key()</b> and passing the new values for <b>n</b>, <b>e</b> and <b>d</b> as parameters to the function. The values <b>n</b> and <b>e</b> must be non-NULL the first time this function is called on a given RSA object. The value <b>d</b> may be NULL. On subsequent calls any of these values may be NULL which means the corresponding RSA field is left untouched. Calling this function transfers the memory management of the values to the RSA object, and therefore the values that have been passed in should not be freed by the caller after this function has been called.</p>
<p>In a similar fashion, the <b>p</b> and <b>q</b> parameters can be obtained and set with <b>RSA_get0_factors()</b> and <b>RSA_set0_factors()</b>, and the <b>dmp1</b>, <b>dmq1</b> and <b>iqmp</b> parameters can be obtained and set with <b>RSA_get0_crt_params()</b> and <b>RSA_set0_crt_params()</b>.</p>
<p>For <b>RSA_get0_key()</b>, <b>RSA_get0_factors()</b>, and <b>RSA_get0_crt_params()</b>, NULL value BIGNUM ** output parameters are permitted. The functions ignore NULL parameters but return values for other, non-NULL, parameters.</p>
<p>For multi-prime RSA, <b>RSA_get0_multi_prime_factors()</b> and <b>RSA_get0_multi_prime_params()</b> can be used to obtain other primes and related CRT parameters. The return values are stored in an array of <b>BIGNUM *</b>. <b>RSA_set0_multi_prime_params()</b> sets a collect of multi-prime 'triplet' members (prime, exponent and coefficient) into an RSA object.</p>
<p>Any of the values <b>n</b>, <b>e</b>, <b>d</b>, <b>p</b>, <b>q</b>, <b>dmp1</b>, <b>dmq1</b>, and <b>iqmp</b> can also be retrieved separately by the corresponding function <b>RSA_get0_n()</b>, <b>RSA_get0_e()</b>, <b>RSA_get0_d()</b>, <b>RSA_get0_p()</b>, <b>RSA_get0_q()</b>, <b>RSA_get0_dmp1()</b>, <b>RSA_get0_dmq1()</b>, and <b>RSA_get0_iqmp()</b>, respectively.</p>
<p><b>RSA_get0_pss_params()</b> is used to retrieve the RSA-PSS parameters.</p>
<p><b>RSA_set_flags()</b> sets the flags in the <b>flags</b> parameter on the RSA object. Multiple flags can be passed in one go (bitwise ORed together). Any flags that are already set are left set. <b>RSA_test_flags()</b> tests to see whether the flags passed in the <b>flags</b> parameter are currently set in the RSA object. Multiple flags can be tested in one go. All flags that are currently set are returned, or zero if none of the flags are set. <b>RSA_clear_flags()</b> clears the specified flags within the RSA object.</p>
<p><b>RSA_get_version()</b> returns the version of an RSA object <b>r</b>.</p> <h2>NOTES</h2>
<p>Values retrieved with <b>RSA_get0_key()</b> are owned by the RSA object used in the call and may therefore <i>not</i> be passed to <b>RSA_set0_key()</b>. If needed, duplicate the received value using <b>BN_dup()</b> and pass the duplicate. The same applies to <b>RSA_get0_factors()</b> and <b>RSA_set0_factors()</b> as well as <b>RSA_get0_crt_params()</b> and <b>RSA_set0_crt_params()</b>.</p>
<p>The caller should obtain the size by calling <b>RSA_get_multi_prime_extra_count()</b> in advance and allocate sufficient buffer to store the return values before calling <b>RSA_get0_multi_prime_factors()</b> and <b>RSA_get0_multi_prime_params()</b>.</p>
<p><b>RSA_set0_multi_prime_params()</b> always clears the original multi-prime triplets in RSA object <b>r</b> and assign the new set of triplets into it.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_set0_key()</b>, <b>RSA_set0_factors()</b>, <b>RSA_set0_crt_params()</b> and <b>RSA_set0_multi_prime_params()</b> return 1 on success or 0 on failure.</p>
<p><b>RSA_get0_n()</b>, <b>RSA_get0_e()</b>, <b>RSA_get0_d()</b>, <b>RSA_get0_p()</b>, <b>RSA_get0_q()</b>, <b>RSA_get0_dmp1()</b>, <b>RSA_get0_dmq1()</b>, and <b>RSA_get0_iqmp()</b> return the respective value.</p>
<p><b>RSA_get0_pss_params()</b> returns a <b>RSA_PSS_PARAMS</b> pointer, or NULL if there is none.</p>
<p><b>RSA_get0_multi_prime_factors()</b> and <b>RSA_get0_multi_prime_crt_params()</b> return 1 on success or 0 on failure.</p>
<p><b>RSA_get_multi_prime_extra_count()</b> returns two less than the number of primes in use, which is 0 for traditional RSA and the number of extra primes for multi-prime RSA.</p>
<p><b>RSA_get_version()</b> returns <b>RSA_ASN1_VERSION_MULTI</b> for multi-prime RSA and <b>RSA_ASN1_VERSION_DEFAULT</b> for normal two-prime RSA, as defined in RFC 8017.</p>
<p><b>RSA_test_flags()</b> returns the current state of the flags in the RSA object.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rsa_new/">RSA_new</a></b>(3), <b>RSA_size</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>RSA_get0_pss_params()</b> function was added in OpenSSL 1.1.1e.</p>
<p>The <b>RSA_get_multi_prime_extra_count()</b>, <b>RSA_get0_multi_prime_factors()</b>, <b>RSA_get0_multi_prime_crt_params()</b>, <b>RSA_set0_multi_prime_params()</b>, and <b>RSA_get_version()</b> functions were added in OpenSSL 1.1.1.</p>
<p>Other functions described here were added in OpenSSL 1.1.0.</p>
<p>All of these functions were deprecated in OpenSSL 3.0.</p>
<p>The <b>RSA_get0_engine()</b> was removed in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
