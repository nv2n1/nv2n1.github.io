---
title: "DH_get0_priv_key(3)"
name: "dh_get0_priv_key"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dh_get0_priv_key/"
description: "DH_get0_pqg, DH_set0_pqg, DH_get0_key, DH_set0_key, DH_get0_p, DH_get0_q, DH_get0_g, DH_get0_priv_key, DH_get0_pub_key, DH_clear_flags, DH_test_flags, DH_set_flags, DH_get_length, DH_set_length – Routines for getting and setting data in a DH object"
---

<p>DH_get0_pqg, DH_set0_pqg, DH_get0_key, DH_set0_key, DH_get0_p, DH_get0_q, DH_get0_g, DH_get0_priv_key, DH_get0_pub_key, DH_clear_flags, DH_test_flags, DH_set_flags, DH_get_length, DH_set_length – Routines for getting and setting data in a DH object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void DH_get0_pqg(const DH *dh,
                  const BIGNUM **p, const BIGNUM **q, const BIGNUM **g);
 int DH_set0_pqg(DH *dh, BIGNUM *p, BIGNUM *q, BIGNUM *g);
 void DH_get0_key(const DH *dh,
                  const BIGNUM **pub_key, const BIGNUM **priv_key);
 int DH_set0_key(DH *dh, BIGNUM *pub_key, BIGNUM *priv_key);
 const BIGNUM *DH_get0_p(const DH *dh);
 const BIGNUM *DH_get0_q(const DH *dh);
 const BIGNUM *DH_get0_g(const DH *dh);
 const BIGNUM *DH_get0_priv_key(const DH *dh);
 const BIGNUM *DH_get0_pub_key(const DH *dh);
 void DH_clear_flags(DH *dh, int flags);
 int DH_test_flags(const DH *dh, int flags);
 void DH_set_flags(DH *dh, int flags);
 long DH_get_length(const DH *dh);
 int DH_set_length(DH *dh, long length);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_get_bn_param</b>(3) for any methods that return a <b>BIGNUM</b>. Refer to <b>EVP_PKEY-DH</b>(7) for more information.</p>
<p>A DH object contains the parameters <i>p</i>, <i>q</i> and <i>g</i>. Note that the <i>q</i> parameter is optional. It also contains a public key (<i>pub_key</i>) and (optionally) a private key (<i>priv_key</i>).</p>
<p>The <i>p</i>, <i>q</i> and <i>g</i> parameters can be obtained by calling <b>DH_get0_pqg()</b>. If the parameters have not yet been set then <i>*p</i>, <i>*q</i> and <i>*g</i> will be set to NULL. Otherwise they are set to pointers to their respective values. These point directly to the internal representations of the values and therefore should not be freed directly. Any of the out parameters <i>p</i>, <i>q</i>, and <i>g</i> can be NULL, in which case no value will be returned for that parameter.</p>
<p>The <i>p</i>, <i>q</i> and <i>g</i> values can be set by calling <b>DH_set0_pqg()</b> and passing the new values for <i>p</i>, <i>q</i> and <i>g</i> as parameters to the function. Calling this function transfers the memory management of the values to the DH object, and therefore the values that have been passed in should not be freed directly after this function has been called. The <i>q</i> parameter may be NULL. <b>DH_set0_pqg()</b> also checks if the parameters associated with <i>p</i> and <i>g</i> and optionally <i>q</i> are associated with known safe prime groups. If it is a safe prime group then the value of <i>q</i> will be set to q = (p - 1) / 2 if <i>q</i> is NULL. The optional length parameter will be set to BN_num_bits(<i>q</i>) if <i>q</i> is not NULL.</p>
<p>To get the public and private key values use the <b>DH_get0_key()</b> function. A pointer to the public key will be stored in <i>*pub_key</i>, and a pointer to the private key will be stored in <i>*priv_key</i>. Either may be NULL if they have not been set yet, although if the private key has been set then the public key must be. The values point to the internal representation of the public key and private key values. This memory should not be freed directly. Any of the out parameters <i>pub_key</i> and <i>priv_key</i> can be NULL, in which case no value will be returned for that parameter.</p>
<p>The public and private key values can be set using <b>DH_set0_key()</b>. Either parameter may be NULL, which means the corresponding DH field is left untouched. As with <b>DH_set0_pqg()</b> this function transfers the memory management of the key values to the DH object, and therefore they should not be freed directly after this function has been called.</p>
<p>Any of the values <i>p</i>, <i>q</i>, <i>g</i>, <i>priv_key</i>, and <i>pub_key</i> can also be retrieved separately by the corresponding function <b>DH_get0_p()</b>, <b>DH_get0_q()</b>, <b>DH_get0_g()</b>, <b>DH_get0_priv_key()</b>, and <b>DH_get0_pub_key()</b>, respectively.</p>
<p><b>DH_set_flags()</b> sets the flags in the <i>flags</i> parameter on the DH object. Multiple flags can be passed in one go (bitwise ORed together). Any flags that are already set are left set. <b>DH_test_flags()</b> tests to see whether the flags passed in the <i>flags</i> parameter are currently set in the DH object. Multiple flags can be tested in one go. All flags that are currently set are returned, or zero if none of the flags are set. <b>DH_clear_flags()</b> clears the specified flags within the DH object.</p>
<p>The <b>DH_get_length()</b> and <b>DH_set_length()</b> functions get and set the optional length parameter associated with this DH object. If the length is nonzero then it is used, otherwise it is ignored. The <i>length</i> parameter indicates the length of the secret exponent (private key) in bits. For safe prime groups the optional length parameter <i>length</i> can be set to a value greater or equal to 2 * maximum_target_security_strength(BN_num_bits(<i>p</i>)) as listed in SP800-56Ar3 Table(s) 25 &amp; 26. These functions are deprecated and should be replaced with <b>EVP_PKEY_CTX_set_params()</b> and <b>EVP_PKEY_get_int_param()</b> using the parameter key <b>OSSL_PKEY_PARAM_DH_PRIV_LEN</b> as described in <b>EVP_PKEY-DH</b>(7).</p> <h2>NOTES</h2>
<p>Values retrieved with <b>DH_get0_key()</b> are owned by the DH object used in the call and may therefore <i>not</i> be passed to <b>DH_set0_key()</b>. If needed, duplicate the received value using <b>BN_dup()</b> and pass the duplicate. The same applies to <b>DH_get0_pqg()</b> and <b>DH_set0_pqg()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>DH_set0_pqg()</b> and <b>DH_set0_key()</b> return 1 on success or 0 on failure.</p>
<p><b>DH_get0_p()</b>, <b>DH_get0_q()</b>, <b>DH_get0_g()</b>, <b>DH_get0_priv_key()</b>, and <b>DH_get0_pub_key()</b> return the respective value, or NULL if it is unset.</p>
<p><b>DH_test_flags()</b> returns the current state of the flags in the DH object.</p>
<p><b>DH_get_length()</b> returns the length of the secret exponent (private key) in bits, or zero if no such length has been explicitly set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b>DH_generate_parameters</b>(3), <b><a href="/docs/linux/man/3-dh_generate_key/">DH_generate_key</a></b>(3), <b><a href="/docs/linux/man/3-dh_set_method/">DH_set_method</a></b>(3), <b><a href="/docs/linux/man/3-dh_size/">DH_size</a></b>(3), <b>DH_meth_new</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 1.1.0.</p>
<p>All of these functions were deprecated in OpenSSL 3.0.</p>
<p>The <b>DH_get0_engine()</b> was removed in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
