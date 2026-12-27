---
title: "RSA_get_default_method(3)"
name: "rsa_get_default_method"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_get_default_method/"
description: "RSA_set_default_method, RSA_get_default_method, RSA_set_method, RSA_get_method, RSA_PKCS1_OpenSSL, RSA_flags, RSA_new_method – select RSA method"
---

<p>RSA_set_default_method, RSA_get_default_method, RSA_set_method, RSA_get_method, RSA_PKCS1_OpenSSL, RSA_flags, RSA_new_method – select RSA method</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void RSA_set_default_method(const RSA_METHOD *meth);
 const RSA_METHOD *RSA_get_default_method(void);
 int RSA_set_method(RSA *rsa, const RSA_METHOD *meth);
 const RSA_METHOD *RSA_get_method(const RSA *rsa);
 const RSA_METHOD *RSA_PKCS1_OpenSSL(void);
 int RSA_flags(const RSA *rsa);
 RSA *RSA_new_method(ENGINE *engine);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use the OSSL_PROVIDER APIs.</p>
<p>An <b>RSA_METHOD</b> specifies the functions that OpenSSL uses for RSA operations. By modifying the method, alternative implementations such as hardware accelerators may be used.</p>
<p>Initially, the default RSA_METHOD is the OpenSSL internal implementation, as returned by <b>RSA_PKCS1_OpenSSL()</b>.</p>
<p><b>RSA_set_default_method()</b> makes <b>meth</b> the default method for all RSA structures created later. <b>NB</b>: This function is not thread-safe and should not be called at the same time as other OpenSSL functions.</p>
<p><b>RSA_get_default_method()</b> returns a pointer to the current default RSA_METHOD.</p>
<p><b>RSA_set_method()</b> selects <b>meth</b> to perform all operations using the key <b>rsa</b>. This will replace the RSA_METHOD used by the RSA key. It is possible to have RSA keys that only work with certain RSA_METHOD implementations, and in such cases attempting to change the RSA_METHOD for the key can have unexpected results.</p>
<p><b>RSA_get_method()</b> returns a pointer to the RSA_METHOD being used by <b>rsa</b>. The return value can only be guaranteed to be valid as long as the RSA key itself is valid and does not have its implementation changed by <b>RSA_set_method()</b>.</p>
<p><b>RSA_flags()</b> returns the <b>flags</b> that are set for <b>rsa</b>'s current RSA_METHOD. See the BUGS section.</p>
<p><b>RSA_new_method()</b> allocates and initializes an RSA structure. <b>engine</b> must be NULL and the RSA_METHOD controlled by <b>RSA_set_default_method()</b> is used.</p>
<p><b>RSA_flags()</b> returns the <b>flags</b> that are set for <b>rsa</b>'s current method.</p>
<p><b>RSA_new_method()</b> allocates and initializes an <b>RSA</b> structure so that <b>method</b> will be used for the RSA operations. If <b>method</b> is <b>NULL</b>, the default method is used.</p> <h2>THE RSA_METHOD STRUCTURE</h2>
<pre> typedef struct rsa_meth_st
 {
     /* name of the implementation */
     const char *name;
     /* encrypt */
     int (*rsa_pub_enc)(int flen, unsigned char *from,
                        unsigned char *to, RSA *rsa, int padding);
     /* verify arbitrary data */
     int (*rsa_pub_dec)(int flen, unsigned char *from,
                        unsigned char *to, RSA *rsa, int padding);
     /* sign arbitrary data */
     int (*rsa_priv_enc)(int flen, unsigned char *from,
                         unsigned char *to, RSA *rsa, int padding);
     /* decrypt */
     int (*rsa_priv_dec)(int flen, unsigned char *from,
                         unsigned char *to, RSA *rsa, int padding);
     /* compute r0 = r0 ^ I mod rsa-&gt;n (May be NULL for some implementations) */
     int (*rsa_mod_exp)(BIGNUM *r0, BIGNUM *I, RSA *rsa);
     /* compute r = a ^ p mod m (May be NULL for some implementations) */
     int (*bn_mod_exp)(BIGNUM *r, BIGNUM *a, const BIGNUM *p,
                       const BIGNUM *m, BN_CTX *ctx, BN_MONT_CTX *m_ctx);
     /* called at RSA_new */
     int (*init)(RSA *rsa);
     /* called at RSA_free */
     int (*finish)(RSA *rsa);
     /*
      * RSA_FLAG_EXT_PKEY        - rsa_mod_exp is called for private key
      *                            operations, even if p,q,dmp1,dmq1,iqmp
      *                            are NULL
      * RSA_METHOD_FLAG_NO_CHECK - don't check pub/private match
      */
     int flags;
     char *app_data; /* ?? */
     int (*rsa_sign)(int type,
                     const unsigned char *m, unsigned int m_length,
                     unsigned char *sigret, unsigned int *siglen, const RSA *rsa);
     int (*rsa_verify)(int dtype,
                       const unsigned char *m, unsigned int m_length,
                       const unsigned char *sigbuf, unsigned int siglen,
                       const RSA *rsa);
     /* keygen. If NULL built-in RSA key generation will be used */
     int (*rsa_keygen)(RSA *rsa, int bits, BIGNUM *e, BN_GENCB *cb);
 } RSA_METHOD;
</pre> <h2>RETURN VALUES</h2>
<p><b>RSA_PKCS1_OpenSSL()</b>, <b>RSA_PKCS1_null_method()</b>, <b>RSA_get_default_method()</b> and <b>RSA_get_method()</b> return pointers to the respective RSA_METHODs.</p>
<p><b>RSA_set_default_method()</b> returns no value.</p>
<p><b>RSA_set_method()</b> returns 1 for success. It always succeeds.</p>
<p><b>RSA_new_method()</b> returns NULL and sets an error code that can be obtained by <b>ERR_get_error</b>(3) if the allocation fails. Otherwise it returns a pointer to the newly allocated structure.</p> <h2>BUGS</h2>
<p>The behaviour of <b>RSA_flags()</b> is a mis-feature that is left as-is for now to avoid creating compatibility problems. RSA functionality, such as the encryption functions, are controlled by the <b>flags</b> value in the RSA key itself, not by the <b>flags</b> value in the RSA_METHOD attached to the RSA key (which is what this function returns). If the flags element of an RSA key is changed, the changes will be honoured by RSA functionality but will not be reflected in the return value of the <b>RSA_flags()</b> function - in effect <b>RSA_flags()</b> behaves more like an <b>RSA_default_flags()</b> function (which does not currently exist).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rsa_new/">RSA_new</a></b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p>
<p>The <b>RSA_null_method()</b>, which was a partial attempt to avoid patent issues, was replaced to always return NULL in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
