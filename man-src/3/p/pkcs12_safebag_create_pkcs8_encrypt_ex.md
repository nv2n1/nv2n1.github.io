---
title: "PKCS12_SAFEBAG_create_pkcs8_encrypt_ex(3)"
name: "pkcs12_safebag_create_pkcs8_encrypt_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_safebag_create_pkcs8_encrypt_ex/"
description: "PKCS12_SAFEBAG_create_cert, PKCS12_SAFEBAG_create_crl, PKCS12_SAFEBAG_create_secret, PKCS12_SAFEBAG_create0_p8inf, PKCS12_SAFEBAG_create0_pkcs8, PKCS12_SAFEBAG_create_pkcs8_encrypt, PKCS12_SAFEBAG_create_pkcs8_encrypt_ex – Create PKCS#12 safeBag objects"
---

<p>PKCS12_SAFEBAG_create_cert, PKCS12_SAFEBAG_create_crl, PKCS12_SAFEBAG_create_secret, PKCS12_SAFEBAG_create0_p8inf, PKCS12_SAFEBAG_create0_pkcs8, PKCS12_SAFEBAG_create_pkcs8_encrypt, PKCS12_SAFEBAG_create_pkcs8_encrypt_ex - Create PKCS#12 safeBag objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 PKCS12_SAFEBAG *PKCS12_SAFEBAG_create_cert(X509 *x509);
 PKCS12_SAFEBAG *PKCS12_SAFEBAG_create_crl(X509_CRL *crl);
 PKCS12_SAFEBAG *PKCS12_SAFEBAG_create_secret(int type, int vtype,
                                              const unsigned char* value,
                                              int len);
 PKCS12_SAFEBAG *PKCS12_SAFEBAG_create0_p8inf(PKCS8_PRIV_KEY_INFO *p8);
 PKCS12_SAFEBAG *PKCS12_SAFEBAG_create0_pkcs8(X509_SIG *p8);
 PKCS12_SAFEBAG *PKCS12_SAFEBAG_create_pkcs8_encrypt(int pbe_nid,
                                                     const char *pass,
                                                     int passlen,
                                                     unsigned char *salt,
                                                     int saltlen, int iter,
                                                     PKCS8_PRIV_KEY_INFO *p8inf);
 PKCS12_SAFEBAG *PKCS12_SAFEBAG_create_pkcs8_encrypt_ex(int pbe_nid,
                                                        const char *pass,
                                                        int passlen,
                                                        unsigned char *salt,
                                                        int saltlen, int iter,
                                                        PKCS8_PRIV_KEY_INFO *p8inf,
                                                        OSSL_LIB_CTX *ctx,
                                                        const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_SAFEBAG_create_cert()</b> creates a new <b>PKCS12_SAFEBAG</b> of type <b>NID_certBag</b> containing the supplied certificate.</p>
<p><b>PKCS12_SAFEBAG_create_crl()</b> creates a new <b>PKCS12_SAFEBAG</b> of type <b>NID_crlBag</b> containing the supplied crl.</p>
<p><b>PKCS12_SAFEBAG_create_secret()</b> creates a new <b>PKCS12_SAFEBAG</b> of type corresponding to a PKCS#12 <b>secretBag</b>. The <b>secretBag</b> contents are tagged as <i>type</i> with an ASN1 value of type <i>vtype</i> constructed using the bytes in <i>value</i> of length <i>len</i>.</p>
<p><b>PKCS12_SAFEBAG_create0_p8inf()</b> creates a new <b>PKCS12_SAFEBAG</b> of type <b>NID_keyBag</b> containing the supplied PKCS8 structure.</p>
<p><b>PKCS12_SAFEBAG_create0_pkcs8()</b> creates a new <b>PKCS12_SAFEBAG</b> of type <b>NID_pkcs8ShroudedKeyBag</b> containing the supplied PKCS8 structure.</p>
<p><b>PKCS12_SAFEBAG_create_pkcs8_encrypt()</b> creates a new <b>PKCS12_SAFEBAG</b> of type <b>NID_pkcs8ShroudedKeyBag</b> by encrypting the supplied PKCS8 <i>p8inf</i>. If <i>pbe_nid</i> is 0, a default encryption algorithm is used. <i>pass</i> is the passphrase and <i>iter</i> is the iteration count. If <i>iter</i> is zero then a default value of 2048 is used. If <i>salt</i> is NULL then a salt is generated randomly.</p>
<p><b>PKCS12_SAFEBAG_create_pkcs8_encrypt_ex()</b> is identical to <b>PKCS12_SAFEBAG_create_pkcs8_encrypt()</b> but allows for a library context <i>ctx</i> and property query <i>propq</i> to be used to select algorithm implementations.</p> <h2>NOTES</h2>
<p><b>PKCS12_SAFEBAG_create_pkcs8_encrypt()</b> makes assumptions regarding the encoding of the given pass phrase. See <b>passphrase-encoding</b>(7) for more information.</p>
<p><b>PKCS12_SAFEBAG_create_secret()</b> was added in OpenSSL 3.0.</p> <h2>RETURN VALUES</h2>
<p>All of these functions return a valid <b>PKCS12_SAFEBAG</b> structure or NULL if an error occurred.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 7292 (&lt;https://tools.ietf.org/html/rfc7292&gt;)</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_create</b>(3), <b>PKCS12_add_safe</b>(3), <b>PKCS12_add_safes</b>(3)</p> <h2>HISTORY</h2>
<p><b>PKCS12_SAFEBAG_create_pkcs8_encrypt_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
