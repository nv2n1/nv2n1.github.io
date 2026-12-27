---
title: "EVP_PBE_CipherInit_ex(3)"
name: "evp_pbe_cipherinit_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pbe_cipherinit_ex/"
description: "EVP_PBE_CipherInit, EVP_PBE_CipherInit_ex, EVP_PBE_find, EVP_PBE_find_ex, EVP_PBE_alg_add_type, EVP_PBE_alg_add – Password based encryption routines"
---

<p>EVP_PBE_CipherInit, EVP_PBE_CipherInit_ex, EVP_PBE_find, EVP_PBE_find_ex, EVP_PBE_alg_add_type, EVP_PBE_alg_add – Password based encryption routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PBE_CipherInit(ASN1_OBJECT *pbe_obj, const char *pass, int passlen,
                        ASN1_TYPE *param, EVP_CIPHER_CTX *ctx, int en_de);
 int EVP_PBE_CipherInit_ex(ASN1_OBJECT *pbe_obj, const char *pass, int passlen,
                           ASN1_TYPE *param, EVP_CIPHER_CTX *ctx, int en_de,
                           OSSL_LIB_CTX *libctx, const char *propq);
 int EVP_PBE_find(int type, int pbe_nid, int *pcnid, int *pmnid,
                  EVP_PBE_KEYGEN **pkeygen);
 int EVP_PBE_find_ex(int type, int pbe_nid, int *pcnid, int *pmnid,
                     EVP_PBE_KEYGEN **pkeygen, EVP_PBE_KEYGEN_EX **keygen_ex);
 int EVP_PBE_alg_add_type(int pbe_type, int pbe_nid, int cipher_nid,
                          int md_nid, EVP_PBE_KEYGEN *keygen);
 int EVP_PBE_alg_add(int nid, const EVP_CIPHER *cipher, const EVP_MD *md,
                     EVP_PBE_KEYGEN *keygen);</code></pre><h2>DESCRIPTION</h2> <h3>PBE operations</h3>
<p><b>EVP_PBE_CipherInit()</b> and <b>EVP_PBE_CipherInit_ex()</b> initialise an <b>EVP_CIPHER_CTX</b> <i>ctx</i> for encryption (<i>en_de</i>=1) or decryption (<i>en_de</i>=0) using the password <i>pass</i> of length <i>passlen</i>. The PBE algorithm type and parameters are extracted from an OID <i>pbe_obj</i> and parameters <i>param</i>.</p>
<p><b>EVP_PBE_CipherInit_ex()</b> also allows the application to specify a library context <i>libctx</i> and property query <i>propq</i> to select appropriate algorithm implementations.</p> <h3>PBE algorithm search</h3>
<p><b>EVP_PBE_find()</b> and <b>EVP_PBE_find_ex()</b> search for a matching algorithm using two parameters:</p>
<p>1. An algorithm type <i>type</i> which can be:</p>
<ul> <li>EVP_PBE_TYPE_OUTER - A PBE algorithm</li> <li>EVP_PBE_TYPE_PRF - A pseudo-random function</li> <li>EVP_PBE_TYPE_KDF - A key derivation function</li>
</ul>
<p>2. A <i>pbe_nid</i> which can represent the algorithm identifier with parameters e.g. <b>NID_pbeWithSHA1AndRC2_CBC</b> or an algorithm class e.g. <b>NID_pbes2</b>.</p>
<p>They return the algorithm's cipher ID <i>pcnid</i>, digest ID <i>pmnid</i> and a key generation function for the algorithm <i>pkeygen</i>. <b>EVP_PBE_CipherInit_ex()</b> also returns an extended key generation function <i>keygen_ex</i> which takes a library context and property query.</p>
<p>If a NULL is supplied for any of <i>pcnid</i>, <i>pmnid</i>, <i>pkeygen</i> or <i>pkeygen_ex</i> then this parameter is not returned.</p> <h3>PBE algorithm add</h3>
<p><b>EVP_PBE_alg_add_type()</b> and <b>EVP_PBE_alg_add()</b> add an algorithm to the list of known algorithms. Their parameters have the same meaning as for <b>EVP_PBE_find()</b> and <b>EVP_PBE_find_ex()</b> functions.</p> <h2>NOTES</h2>
<p>The arguments <i>pbe_obj</i> and <i>param</i> to <b>EVP_PBE_CipherInit()</b> and <b>EVP_PBE_CipherInit_ex()</b> together form an <b>X509_ALGOR</b> and can often be extracted directly from this structure.</p> <h2>RETURN VALUES</h2>
<p>Return value is 1 for success and 0 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b>PKCS5_PBE_keyivgen</b>(3), <b>PKCS12_PBE_keyivgen_ex</b>(3), <b>PKCS5_v2_PBE_keyivgen_ex</b>(3), <b>PKCS12_pbe_crypt_ex</b>(3), <b>PKCS12_create_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>EVP_PBE_CipherInit_ex()</b> and <b>EVP_PBE_find_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
