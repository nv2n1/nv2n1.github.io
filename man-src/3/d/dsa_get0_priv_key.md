---
title: "DSA_get0_priv_key(3)"
name: "dsa_get0_priv_key"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_get0_priv_key/"
description: "DSA_get0_pqg, DSA_set0_pqg, DSA_get0_key, DSA_set0_key, DSA_get0_p, DSA_get0_q, DSA_get0_g, DSA_get0_pub_key, DSA_get0_priv_key, DSA_clear_flags, DSA_test_flags, DSA_set_flags – Routines for getting and setting data in a DSA object"
---

<p>DSA_get0_pqg, DSA_set0_pqg, DSA_get0_key, DSA_set0_key, DSA_get0_p, DSA_get0_q, DSA_get0_g, DSA_get0_pub_key, DSA_get0_priv_key, DSA_clear_flags, DSA_test_flags, DSA_set_flags – Routines for getting and setting data in a DSA object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void DSA_get0_pqg(const DSA *d,
                   const BIGNUM **p, const BIGNUM **q, const BIGNUM **g);
 int DSA_set0_pqg(DSA *d, BIGNUM *p, BIGNUM *q, BIGNUM *g);
 void DSA_get0_key(const DSA *d,
                   const BIGNUM **pub_key, const BIGNUM **priv_key);
 int DSA_set0_key(DSA *d, BIGNUM *pub_key, BIGNUM *priv_key);
 const BIGNUM *DSA_get0_p(const DSA *d);
 const BIGNUM *DSA_get0_q(const DSA *d);
 const BIGNUM *DSA_get0_g(const DSA *d);
 const BIGNUM *DSA_get0_pub_key(const DSA *d);
 const BIGNUM *DSA_get0_priv_key(const DSA *d);
 void DSA_clear_flags(DSA *d, int flags);
 int DSA_test_flags(const DSA *d, int flags);
 void DSA_set_flags(DSA *d, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_get_bn_param</b>(3).</p>
<p>A DSA object contains the parameters <b>p</b>, <b>q</b> and <b>g</b>. It also contains a public key (<b>pub_key</b>) and (optionally) a private key (<b>priv_key</b>).</p>
<p>The <b>p</b>, <b>q</b> and <b>g</b> parameters can be obtained by calling <b>DSA_get0_pqg()</b>. If the parameters have not yet been set then <b>*p</b>, <b>*q</b> and <b>*g</b> will be set to NULL. Otherwise they are set to pointers to their respective values. These point directly to the internal representations of the values and therefore should not be freed directly.</p>
<p>The <b>p</b>, <b>q</b> and <b>g</b> values can be set by calling <b>DSA_set0_pqg()</b> and passing the new values for <b>p</b>, <b>q</b> and <b>g</b> as parameters to the function. Calling this function transfers the memory management of the values to the DSA object, and therefore the values that have been passed in should not be freed directly after this function has been called.</p>
<p>To get the public and private key values use the <b>DSA_get0_key()</b> function. A pointer to the public key will be stored in <b>*pub_key</b>, and a pointer to the private key will be stored in <b>*priv_key</b>. Either may be NULL if they have not been set yet, although if the private key has been set then the public key must be. The values point to the internal representation of the public key and private key values. This memory should not be freed directly.</p>
<p>The public and private key values can be set using <b>DSA_set0_key()</b>. The public key must be non-NULL the first time this function is called on a given DSA object. The private key may be NULL. On subsequent calls, either may be NULL, which means the corresponding DSA field is left untouched. As for <b>DSA_set0_pqg()</b> this function transfers the memory management of the key values to the DSA object, and therefore they should not be freed directly after this function has been called.</p>
<p>Any of the values <b>p</b>, <b>q</b>, <b>g</b>, <b>priv_key</b>, and <b>pub_key</b> can also be retrieved separately by the corresponding function <b>DSA_get0_p()</b>, <b>DSA_get0_q()</b>, <b>DSA_get0_g()</b>, <b>DSA_get0_priv_key()</b>, and <b>DSA_get0_pub_key()</b>, respectively.</p>
<p><b>DSA_set_flags()</b> sets the flags in the <b>flags</b> parameter on the DSA object. Multiple flags can be passed in one go (bitwise ORed together). Any flags that are already set are left set. <b>DSA_test_flags()</b> tests to see whether the flags passed in the <b>flags</b> parameter are currently set in the DSA object. Multiple flags can be tested in one go. All flags that are currently set are returned, or zero if none of the flags are set. <b>DSA_clear_flags()</b> clears the specified flags within the DSA object.</p> <h2>NOTES</h2>
<p>Values retrieved with <b>DSA_get0_key()</b> are owned by the DSA object used in the call and may therefore <i>not</i> be passed to <b>DSA_set0_key()</b>. If needed, duplicate the received value using <b>BN_dup()</b> and pass the duplicate. The same applies to <b>DSA_get0_pqg()</b> and <b>DSA_set0_pqg()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>DSA_set0_pqg()</b> and <b>DSA_set0_key()</b> return 1 on success or 0 on failure.</p>
<p><b>DSA_test_flags()</b> returns the current state of the flags in the DSA object.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_get_bn_param</b>(3), <b>DSA_new</b>(3), <b>DSA_new</b>(3), <b>DSA_generate_parameters</b>(3), <b>DSA_generate_key</b>(3), <b>DSA_dup_DH</b>(3), <b>DSA_do_sign</b>(3), <b>DSA_set_method</b>(3), <b>DSA_SIG_new</b>(3), <b>DSA_sign</b>(3), <b>DSA_size</b>(3), <b>DSA_meth_new</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 1.1.0 and deprecated in OpenSSL 3.0.</p>
<p>The <b>DSA_get0_engine()</b> was removed in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
