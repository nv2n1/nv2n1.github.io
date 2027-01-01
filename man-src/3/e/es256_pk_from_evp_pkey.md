---
title: "es256_pk_from_EVP_PKEY(3)"
name: "es256_pk_from_evp_pkey"
section: "3"
letter: "e"
url: "/docs/linux/man/3-es256_pk_from_evp_pkey/"
description: "es256_pk_new, es256_pk_free, es256_pk_from_EC_KEY, es256_pk_from_EVP_PKEY, es256_pk_from_ptr, es256_pk_to_EVP_PKEY – FIDO2 COSE ES256 API"
---

<p><code>es256_pk_new</code>, <code>es256_pk_free</code>, <code>es256_pk_from_EC_KEY</code>, <code>es256_pk_from_EVP_PKEY</code>, <code>es256_pk_from_ptr</code>, <code>es256_pk_to_EVP_PKEY</code> – FIDO2 COSE ES256 API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;openssl/ec.h&gt;
#include &lt;fido/es256.h&gt;
es256_pk_t *
es256_pk_new(void);
void
es256_pk_free(es256_pk_t **pkp);
int
es256_pk_from_EC_KEY(es256_pk_t *pk, const EC_KEY *ec);
int
es256_pk_from_EVP_PKEY(es256_pk_t *pk, const EVP_PKEY *pkey);
int
es256_pk_from_ptr(es256_pk_t *pk, const void *ptr, size_t len);
EVP_PKEY *
es256_pk_to_EVP_PKEY(const es256_pk_t *pk);</code></pre><h2>DESCRIPTION</h2>
<p>ES256 is the name given in the CBOR Object Signing and Encryption (COSE) RFC to ECDSA over P-256 with SHA-256. The COSE ES256 API of <i>libfido2</i> is an auxiliary API with routines to convert between the different ECDSA public key types used in <i>libfido2</i> and <i>OpenSSL</i>.</p>
<p>In <i>libfido2</i>, ES256 public keys are abstracted by the <var>es256_pk_t</var> type.</p>
<p>The <code>es256_pk_new</code>() function returns a pointer to a newly allocated, empty <var>es256_pk_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>es256_pk_free</code>() function releases the memory backing <var>*pkp</var>, where <var>*pkp</var> must have been previously allocated by <code>es256_pk_new</code>(). On return, <var>*pkp</var> is set to NULL. Either <var>pkp</var> or <var>*pkp</var> may be NULL, in which case <code>es256_pk_free</code>() is a NOP.</p>
<p>The <code>es256_pk_from_EC_KEY</code>() function fills <var>pk</var> with the contents of <var>ec</var>. No references to <var>ec</var> are kept.</p>
<p>The <code>es256_pk_from_EVP_PKEY</code>() function fills <var>pk</var> with the contents of <var>pkey</var>. No references to <var>pkey</var> are kept.</p>
<p>The <code>es256_pk_from_ptr</code>() function fills <var>pk</var> with the contents of <var>ptr</var>, where <var>ptr</var> points to <var>len</var> bytes. The <var>ptr</var> pointer may point to an uncompressed point, or to the concatenation of the x and y coordinates. No references to <var>ptr</var> are kept.</p>
<p>The <code>es256_pk_to_EVP_PKEY</code>() function converts <var>pk</var> to a newly allocated <var>EVP_PKEY</var> type with a reference count of 1. No internal references to the returned pointer are kept. If an error occurs, <code>es256_pk_to_EVP_PKEY</code>() returns NULL.</p> <h2>RETURN VALUES</h2>
<p>The <code>es256_pk_from_EC_KEY</code>(), <code>es256_pk_from_EVP_PKEY</code>(), and <code>es256_pk_from_ptr</code>() functions return <code>FIDO_OK</code> on success. On error, a different error code defined in <code>&lt;fido/err.h&gt;</code> is returned.</p> <h2>SEE ALSO</h2>
<p>eddsa_pk_new(3), es384_pk_new(3), fido_assert_verify(3), fido_cred_pubkey_ptr(3), rs256_pk_new(3)</p>
