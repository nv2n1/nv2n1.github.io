---
title: "PEM_write_bio_NETSCAPE_CERT_SEQUENCE(3)"
name: "pem_write_bio_netscape_cert_sequence"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pem_write_bio_netscape_cert_sequence/"
description: "DECLARE_PEM_rw, PEM_read_CMS, PEM_read_bio_CMS, PEM_write_CMS, PEM_write_bio_CMS, PEM_write_DHxparams, PEM_write_bio_DHxparams, PEM_read_ECPKParameters, PEM_read_bio_ECPKParameters, PEM_write_ECPKParameters, PEM_write_bio_ECPKParameters, PEM_read_ECPrivateKey, PEM_write_ECPrivateKey, PEM_write_bio_ECPrivateKey, PEM_read_EC_PUBKEY, PEM_read_bio_EC_PUBKEY, PEM_write_EC_PUBKEY, PEM_write_bio_EC_PUBKEY, PEM_read_NETSCAPE_CERT_SEQUENCE, PEM_read_bio_NETSCAPE_CERT_SEQUENCE, PEM_write_NETSCAPE_CERT_SEQUENCE, PEM_write_bio_NETSCAPE_CERT_SEQUENCE, PEM_read_PKCS8, PEM_read_bio_PKCS8, PEM_write_PKCS8, PEM_write_bio_PKCS8, PEM_write_PKCS8_PRIV_KEY_INFO, PEM_read_bio_PKCS8_PRIV_KEY_INFO, PEM_read_PKCS8_PRIV_KEY_INFO, PEM_write_bio_PKCS8_PRIV_KEY_INFO, PEM_read_SSL_SESSION, PEM_read_bio_SSL_SESSION, PEM_write_SSL_SESSION, PEM_write_bio_SSL_SESSION, PEM_read_X509_PUBKEY, PEM_read_bio_X509_PUBKEY, PEM_write_X509_PUBKEY, PEM_write_bio_X509_PUBKEY – PEM object encoding routines"
---

<p>DECLARE_PEM_rw, PEM_read_CMS, PEM_read_bio_CMS, PEM_write_CMS, PEM_write_bio_CMS, PEM_write_DHxparams, PEM_write_bio_DHxparams, PEM_read_ECPKParameters, PEM_read_bio_ECPKParameters, PEM_write_ECPKParameters, PEM_write_bio_ECPKParameters, PEM_read_ECPrivateKey, PEM_write_ECPrivateKey, PEM_write_bio_ECPrivateKey, PEM_read_EC_PUBKEY, PEM_read_bio_EC_PUBKEY, PEM_write_EC_PUBKEY, PEM_write_bio_EC_PUBKEY, PEM_read_NETSCAPE_CERT_SEQUENCE, PEM_read_bio_NETSCAPE_CERT_SEQUENCE, PEM_write_NETSCAPE_CERT_SEQUENCE, PEM_write_bio_NETSCAPE_CERT_SEQUENCE, PEM_read_PKCS8, PEM_read_bio_PKCS8, PEM_write_PKCS8, PEM_write_bio_PKCS8, PEM_write_PKCS8_PRIV_KEY_INFO, PEM_read_bio_PKCS8_PRIV_KEY_INFO, PEM_read_PKCS8_PRIV_KEY_INFO, PEM_write_bio_PKCS8_PRIV_KEY_INFO, PEM_read_SSL_SESSION, PEM_read_bio_SSL_SESSION, PEM_write_SSL_SESSION, PEM_write_bio_SSL_SESSION, PEM_read_X509_PUBKEY, PEM_read_bio_X509_PUBKEY, PEM_write_X509_PUBKEY, PEM_write_bio_X509_PUBKEY - PEM object encoding routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pem.h&gt;
 DECLARE_PEM_rw(name, TYPE)
 TYPE *PEM_read_TYPE(FILE *fp, TYPE **a, pem_password_cb *cb, void *u);
 TYPE *PEM_read_bio_TYPE(BIO *bp, TYPE **a, pem_password_cb *cb, void *u);
 int PEM_write_TYPE(FILE *fp, const TYPE *a);
 int PEM_write_bio_TYPE(BIO *bp, const TYPE *a);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #include &lt;openssl/pem.h&gt;
 int PEM_write_DHxparams(FILE *out, const DH *dh);
 int PEM_write_bio_DHxparams(BIO *out, const DH *dh);
 EC_GROUP *PEM_read_ECPKParameters(FILE *fp, EC_GROUP **x, pem_password_cb *cb, void *u);
 EC_GROUP *PEM_read_bio_ECPKParameters(BIO *bp, EC_GROUP **x, pem_password_cb *cb, void *u);
 int PEM_write_ECPKParameters(FILE *out, const EC_GROUP *x);
 int PEM_write_bio_ECPKParameters(BIO *out, const EC_GROUP *x),
 EC_KEY *PEM_read_EC_PUBKEY(FILE *fp, EC_KEY **x, pem_password_cb *cb, void *u);
 EC_KEY *PEM_read_bio_EC_PUBKEY(BIO *bp, EC_KEY **x, pem_password_cb *cb, void *u);
 int PEM_write_EC_PUBKEY(FILE *out, const EC_KEY *x);
 int PEM_write_bio_EC_PUBKEY(BIO *out, const EC_KEY *x);
 EC_KEY *PEM_read_ECPrivateKey(FILE *out, EC_KEY **x, pem_password_cb *cb, void *u);
 EC_KEY *PEM_read_bio_ECPrivateKey(BIO *out, EC_KEY **x, pem_password_cb *cb, void *u);
 int PEM_write_ECPrivateKey(FILE *out, const EC_KEY *x, const EVP_CIPHER *enc,
                            const unsigned char *kstr, int klen,
                            pem_password_cb *cb, void *u);
 int PEM_write_bio_ECPrivateKey(BIO *out, const EC_KEY *x, const EVP_CIPHER *enc,
                                const unsigned char *kstr, int klen,
                                pem_password_cb *cb, void *u);</code></pre><h2>DESCRIPTION</h2>
<p>To replace the deprecated functions listed above, applications should use the <b>EVP_PKEY</b> type and <b>OSSL_DECODER_from_bio()</b> and <b>OSSL_ENCODER_to_bio()</b> to read and write PEM data containing key parameters or private and public keys.</p>
<p>In the description below, <b><i>TYPE</i></b><b></b> is used as a placeholder for any of the OpenSSL datatypes, such as <b>X509</b>. The macro <b>DECLARE_PEM_rw</b> expands to the set of declarations shown in the next four lines of the synopsis.</p>
<p>These routines convert between local instances of ASN1 datatypes and the PEM encoding. For more information on the templates, see <b>ASN1_ITEM</b>(3). For more information on the lower-level routines used by the functions here, see <b>PEM_read</b>(3).</p>
<p><b>PEM_read_</b><b><i>TYPE</i></b>() reads a PEM-encoded object of <b></b><b><i>TYPE</i></b><b></b> from the file <i>fp</i> and returns it. The <i>cb</i> and <i>u</i> parameters are as described in <b>pem_password_cb</b>(3).</p>
<p><b>PEM_read_bio_</b><b><i>TYPE</i></b>() is similar to <b>PEM_read_</b><b><i>TYPE</i></b><b></b>() but reads from the BIO <i>bp</i>.</p>
<p><b>PEM_write_</b><b><i>TYPE</i></b>() writes the PEM encoding of the object <i>a</i> to the file <i>fp</i>.</p>
<p><b>PEM_write_bio_</b><b><i>TYPE</i></b>() similarly writes to the BIO <i>bp</i>.</p> <h2>NOTES</h2>
<p>These functions make no assumption regarding the pass phrase received from the password callback. It will simply be treated as a byte sequence.</p> <h2>RETURN VALUES</h2>
<p><b>PEM_read_</b><b><i>TYPE</i></b>() and <b>PEM_read_bio_</b><b><i>TYPE</i></b><b></b>() return a pointer to an allocated object, which should be released by calling <b></b><b><i>TYPE</i></b><b>_free</b>(), or NULL on error.</p>
<p><b>PEM_write_</b><b><i>TYPE</i></b>() and <b>PEM_write_bio_</b><b><i>TYPE</i></b><b></b>() return 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>PEM_read</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p>The functions <b>PEM_write_DHxparams()</b>, <b>PEM_write_bio_DHxparams()</b>, <b>PEM_read_ECPKParameters()</b>, <b>PEM_read_bio_ECPKParameters()</b>, <b>PEM_write_ECPKParameters()</b>, <b>PEM_write_bio_ECPKParameters()</b>, <b>PEM_read_EC_PUBKEY()</b>, <b>PEM_read_bio_EC_PUBKEY()</b>, <b>PEM_write_EC_PUBKEY()</b>, <b>PEM_write_bio_EC_PUBKEY()</b>, <b>PEM_read_ECPrivateKey()</b>, <b>PEM_read_bio_ECPrivateKey()</b>, <b>PEM_write_ECPrivateKey()</b> and <b>PEM_write_bio_ECPrivateKey()</b> were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
