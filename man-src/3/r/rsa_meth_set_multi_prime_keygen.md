---
title: "RSA_meth_set_multi_prime_keygen(3)"
name: "rsa_meth_set_multi_prime_keygen"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_meth_set_multi_prime_keygen/"
description: "RSA_meth_get0_app_data, RSA_meth_set0_app_data, RSA_meth_new, RSA_meth_free, RSA_meth_dup, RSA_meth_get0_name, RSA_meth_set1_name, RSA_meth_get_flags, RSA_meth_set_flags, RSA_meth_get_pub_enc, RSA_meth_set_pub_enc, RSA_meth_get_pub_dec, RSA_meth_set_pub_dec, RSA_meth_get_priv_enc, RSA_meth_set_priv_enc, RSA_meth_get_priv_dec, RSA_meth_set_priv_dec, RSA_meth_get_mod_exp, RSA_meth_set_mod_exp, RSA_meth_get_bn_mod_exp, RSA_meth_set_bn_mod_exp, RSA_meth_get_init, RSA_meth_set_init, RSA_meth_get_finish, RSA_meth_set_finish, RSA_meth_get_sign, RSA_meth_set_sign, RSA_meth_get_verify, RSA_meth_set_verify, RSA_meth_get_keygen, RSA_meth_set_keygen, RSA_meth_get_multi_prime_keygen, RSA_meth_set_multi_prime_keygen – Routines to build up RSA methods"
---

<p>RSA_meth_get0_app_data, RSA_meth_set0_app_data, RSA_meth_new, RSA_meth_free, RSA_meth_dup, RSA_meth_get0_name, RSA_meth_set1_name, RSA_meth_get_flags, RSA_meth_set_flags, RSA_meth_get_pub_enc, RSA_meth_set_pub_enc, RSA_meth_get_pub_dec, RSA_meth_set_pub_dec, RSA_meth_get_priv_enc, RSA_meth_set_priv_enc, RSA_meth_get_priv_dec, RSA_meth_set_priv_dec, RSA_meth_get_mod_exp, RSA_meth_set_mod_exp, RSA_meth_get_bn_mod_exp, RSA_meth_set_bn_mod_exp, RSA_meth_get_init, RSA_meth_set_init, RSA_meth_get_finish, RSA_meth_set_finish, RSA_meth_get_sign, RSA_meth_set_sign, RSA_meth_get_verify, RSA_meth_set_verify, RSA_meth_get_keygen, RSA_meth_set_keygen, RSA_meth_get_multi_prime_keygen, RSA_meth_set_multi_prime_keygen - Routines to build up RSA methods</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> RSA_METHOD *RSA_meth_new(const char *name, int flags);
 void RSA_meth_free(RSA_METHOD *meth);
 RSA_METHOD *RSA_meth_dup(const RSA_METHOD *meth);
 const char *RSA_meth_get0_name(const RSA_METHOD *meth);
 int RSA_meth_set1_name(RSA_METHOD *meth, const char *name);
 int RSA_meth_get_flags(const RSA_METHOD *meth);
 int RSA_meth_set_flags(RSA_METHOD *meth, int flags);
 void *RSA_meth_get0_app_data(const RSA_METHOD *meth);
 int RSA_meth_set0_app_data(RSA_METHOD *meth, void *app_data);
 int (*RSA_meth_get_pub_enc(const RSA_METHOD *meth))(int flen, const unsigned char *from,
                                                     unsigned char *to, RSA *rsa, int padding);
 int RSA_meth_set_pub_enc(RSA_METHOD *rsa,
                          int (*pub_enc)(int flen, const unsigned char *from,
                                         unsigned char *to, RSA *rsa,
                                         int padding));
 int (*RSA_meth_get_pub_dec(const RSA_METHOD *meth))
     (int flen, const unsigned char *from,
      unsigned char *to, RSA *rsa, int padding);
 int RSA_meth_set_pub_dec(RSA_METHOD *rsa,
                          int (*pub_dec)(int flen, const unsigned char *from,
                                         unsigned char *to, RSA *rsa,
                                         int padding));
 int (*RSA_meth_get_priv_enc(const RSA_METHOD *meth))(int flen, const unsigned char *from,
                                                      unsigned char *to, RSA *rsa,
                                                      int padding);
 int RSA_meth_set_priv_enc(RSA_METHOD *rsa,
                           int (*priv_enc)(int flen, const unsigned char *from,
                                           unsigned char *to, RSA *rsa, int padding));
 int (*RSA_meth_get_priv_dec(const RSA_METHOD *meth))(int flen, const unsigned char *from,
                                                      unsigned char *to, RSA *rsa,
                                                      int padding);
 int RSA_meth_set_priv_dec(RSA_METHOD *rsa,
                           int (*priv_dec)(int flen, const unsigned char *from,
                                           unsigned char *to, RSA *rsa, int padding));
 /* Can be null */
 int (*RSA_meth_get_mod_exp(const RSA_METHOD *meth))(BIGNUM *r0, const BIGNUM *i,
                                                     RSA *rsa, BN_CTX *ctx);
 int RSA_meth_set_mod_exp(RSA_METHOD *rsa,
                          int (*mod_exp)(BIGNUM *r0, const BIGNUM *i, RSA *rsa,
                                         BN_CTX *ctx));
 /* Can be null */
 int (*RSA_meth_get_bn_mod_exp(const RSA_METHOD *meth))(BIGNUM *r, const BIGNUM *a,
                                                        const BIGNUM *p, const BIGNUM *m,
                                                        BN_CTX *ctx, BN_MONT_CTX *m_ctx);
 int RSA_meth_set_bn_mod_exp(RSA_METHOD *rsa,
                             int (*bn_mod_exp)(BIGNUM *r, const BIGNUM *a,
                                               const BIGNUM *p, const BIGNUM *m,
                                               BN_CTX *ctx, BN_MONT_CTX *m_ctx));
 /* called at new */
 int (*RSA_meth_get_init(const RSA_METHOD *meth) (RSA *rsa);
 int RSA_meth_set_init(RSA_METHOD *rsa, int (*init (RSA *rsa));
 /* called at free */
 int (*RSA_meth_get_finish(const RSA_METHOD *meth))(RSA *rsa);
 int RSA_meth_set_finish(RSA_METHOD *rsa, int (*finish)(RSA *rsa));
 int (*RSA_meth_get_sign(const RSA_METHOD *meth))(int type, const unsigned char *m,
                                                  unsigned int m_length,
                                                  unsigned char *sigret,
                                                  unsigned int *siglen, const RSA *rsa);
 int RSA_meth_set_sign(RSA_METHOD *rsa,
                       int (*sign)(int type, const unsigned char *m,
                                   unsigned int m_length, unsigned char *sigret,
                                   unsigned int *siglen, const RSA *rsa));
 int (*RSA_meth_get_verify(const RSA_METHOD *meth))(int dtype, const unsigned char *m,
                                                    unsigned int m_length,
                                                    const unsigned char *sigbuf,
                                                    unsigned int siglen, const RSA *rsa);
 int RSA_meth_set_verify(RSA_METHOD *rsa,
                         int (*verify)(int dtype, const unsigned char *m,
                                       unsigned int m_length,
                                       const unsigned char *sigbuf,
                                       unsigned int siglen, const RSA *rsa));
 int (*RSA_meth_get_keygen(const RSA_METHOD *meth))(RSA *rsa, int bits, BIGNUM *e,
                                                    BN_GENCB *cb);
 int RSA_meth_set_keygen(RSA_METHOD *rsa,
                         int (*keygen)(RSA *rsa, int bits, BIGNUM *e,
                                       BN_GENCB *cb));
 int (*RSA_meth_get_multi_prime_keygen(const RSA_METHOD *meth))(RSA *rsa, int bits,
                                                                int primes, BIGNUM *e,
                                                                BN_GENCB *cb);
 int RSA_meth_set_multi_prime_keygen(RSA_METHOD *meth,
                                     int (*keygen) (RSA *rsa, int bits,
                                                    int primes, BIGNUM *e,
                                                    BN_GENCB *cb));</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use the OSSL_PROVIDER APIs.</p>
<p>The <b>RSA_METHOD</b> type is a structure used for the provision of custom RSA implementations. It provides a set of functions used by OpenSSL for the implementation of the various RSA capabilities.</p>
<p><b>RSA_meth_new()</b> creates a new <b>RSA_METHOD</b> structure. It should be given a unique <b>name</b> and a set of <b>flags</b>. The <b>name</b> should be a NULL terminated string, which will be duplicated and stored in the <b>RSA_METHOD</b> object. It is the callers responsibility to free the original string. The flags will be used during the construction of a new <b>RSA</b> object based on this <b>RSA_METHOD</b>. Any new <b>RSA</b> object will have those flags set by default.</p>
<p><b>RSA_meth_dup()</b> creates a duplicate copy of the <b>RSA_METHOD</b> object passed as a parameter. This might be useful for creating a new <b>RSA_METHOD</b> based on an existing one, but with some differences.</p>
<p><b>RSA_meth_free()</b> destroys an <b>RSA_METHOD</b> structure and frees up any memory associated with it. If the argument is NULL, nothing is done.</p>
<p><b>RSA_meth_get0_name()</b> will return a pointer to the name of this RSA_METHOD. This is a pointer to the internal name string and so should not be freed by the caller. <b>RSA_meth_set1_name()</b> sets the name of the RSA_METHOD to <b>name</b>. The string is duplicated and the copy is stored in the RSA_METHOD structure, so the caller remains responsible for freeing the memory associated with the name.</p>
<p><b>RSA_meth_get_flags()</b> returns the current value of the flags associated with this RSA_METHOD. <b>RSA_meth_set_flags()</b> provides the ability to set these flags.</p>
<p>The functions <b>RSA_meth_get0_app_data()</b> and <b>RSA_meth_set0_app_data()</b> provide the ability to associate implementation specific data with the RSA_METHOD. It is the application's responsibility to free this data before the RSA_METHOD is freed via a call to <b>RSA_meth_free()</b>.</p>
<p><b>RSA_meth_get_sign()</b> and <b>RSA_meth_set_sign()</b> get and set the function used for creating an RSA signature respectively. This function will be called in response to the application calling <b>RSA_sign()</b>. The parameters for the function have the same meaning as for <b>RSA_sign()</b>.</p>
<p><b>RSA_meth_get_verify()</b> and <b>RSA_meth_set_verify()</b> get and set the function used for verifying an RSA signature respectively. This function will be called in response to the application calling <b>RSA_verify()</b>. The parameters for the function have the same meaning as for <b>RSA_verify()</b>.</p>
<p><b>RSA_meth_get_mod_exp()</b> and <b>RSA_meth_set_mod_exp()</b> get and set the function used for CRT computations.</p>
<p><b>RSA_meth_get_bn_mod_exp()</b> and <b>RSA_meth_set_bn_mod_exp()</b> get and set the function used for CRT computations, specifically the following value:</p>

<pre> r = a ^ p mod m
</pre>
<p>Both the <b>mod_exp()</b> and <b>bn_mod_exp()</b> functions are called by the default OpenSSL method during encryption, decryption, signing and verification.</p>
<p><b>RSA_meth_get_init()</b> and <b>RSA_meth_set_init()</b> get and set the function used for creating a new RSA instance respectively. This function will be called in response to the application calling <b>RSA_new()</b> (if the current default RSA_METHOD is this one) or <b>RSA_new_method()</b>. The <b>RSA_new()</b> and <b>RSA_new_method()</b> functions will allocate the memory for the new RSA object, and a pointer to this newly allocated structure will be passed as a parameter to the function. This function may be NULL.</p>
<p><b>RSA_meth_get_finish()</b> and <b>RSA_meth_set_finish()</b> get and set the function used for destroying an instance of an RSA object respectively. This function will be called in response to the application calling <b>RSA_free()</b>. A pointer to the RSA to be destroyed is passed as a parameter. The destroy function should be used for RSA implementation specific clean up. The memory for the RSA itself should not be freed by this function. This function may be NULL.</p>
<p><b>RSA_meth_get_keygen()</b> and <b>RSA_meth_set_keygen()</b> get and set the function used for generating a new RSA key pair respectively. This function will be called in response to the application calling <b>RSA_generate_key_ex()</b>. The parameter for the function has the same meaning as for <b>RSA_generate_key_ex()</b>.</p>
<p><b>RSA_meth_get_multi_prime_keygen()</b> and <b>RSA_meth_set_multi_prime_keygen()</b> get and set the function used for generating a new multi-prime RSA key pair respectively. This function will be called in response to the application calling <b>RSA_generate_multi_prime_key()</b>. The parameter for the function has the same meaning as for <b>RSA_generate_multi_prime_key()</b>.</p>
<p><b>RSA_meth_get_pub_enc()</b>, <b>RSA_meth_set_pub_enc()</b>, <b>RSA_meth_get_pub_dec()</b>, <b>RSA_meth_set_pub_dec()</b>, <b>RSA_meth_get_priv_enc()</b>, <b>RSA_meth_set_priv_enc()</b>, <b>RSA_meth_get_priv_dec()</b>, <b>RSA_meth_set_priv_dec()</b> get and set the functions used for public and private key encryption and decryption. These functions will be called in response to the application calling <b>RSA_public_encrypt()</b>, <b>RSA_private_decrypt()</b>, <b>RSA_private_encrypt()</b> and <b>RSA_public_decrypt()</b> and take the same parameters as those.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_meth_new()</b> and <b>RSA_meth_dup()</b> return the newly allocated RSA_METHOD object or NULL on failure.</p>
<p><b>RSA_meth_get0_name()</b> and <b>RSA_meth_get_flags()</b> return the name and flags associated with the RSA_METHOD respectively.</p>
<p>All other RSA_meth_get_*() functions return the appropriate function pointer that has been set in the RSA_METHOD, or NULL if no such pointer has yet been set.</p>
<p>RSA_meth_set1_name and all RSA_meth_set_*() functions return 1 on success or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rsa_new/">RSA_new</a></b>(3), <b>RSA_generate_key_ex</b>(3), <b>RSA_sign</b>(3), <b><a href="/docs/linux/man/3-rsa_set_method/">RSA_set_method</a></b>(3), <b>RSA_size</b>(3), <b>RSA_get0_key</b>(3), <b>RSA_generate_multi_prime_key</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p>
<p><b>RSA_meth_get_multi_prime_keygen()</b> and <b>RSA_meth_set_multi_prime_keygen()</b> were added in OpenSSL 1.1.1.</p>
<p>Other functions described here were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
