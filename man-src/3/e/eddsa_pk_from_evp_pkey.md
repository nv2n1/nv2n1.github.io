---
title: "eddsa_pk_from_EVP_PKEY(3)"
name: "eddsa_pk_from_evp_pkey"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eddsa_pk_from_evp_pkey/"
description: "eddsa_pk_new, eddsa_pk_free, eddsa_pk_from_EVP_PKEY, eddsa_pk_from_ptr, eddsa_pk_to_EVP_PKEY – FIDO2 COSE EDDSA API"
---

<p><code>eddsa_pk_new</code>, <code>eddsa_pk_free</code>, <code>eddsa_pk_from_EVP_PKEY</code>, <code>eddsa_pk_from_ptr</code>, <code>eddsa_pk_to_EVP_PKEY</code> – FIDO2 COSE EDDSA API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;openssl/evp.h&gt;
#include &lt;fido/eddsa.h&gt;
eddsa_pk_t *
eddsa_pk_new(void);
void
eddsa_pk_free(eddsa_pk_t **pkp);
int
eddsa_pk_from_EVP_PKEY(eddsa_pk_t *pk, const EVP_PKEY *pkey);
int
eddsa_pk_from_ptr(eddsa_pk_t *pk, const void *ptr, size_t len);
EVP_PKEY *
eddsa_pk_to_EVP_PKEY(const eddsa_pk_t *pk);</code></pre><h2>DESCRIPTION</h2>
<p>EDDSA is the name given in the CBOR Object Signing and Encryption (COSE) RFC to EDDSA over Curve25519 with SHA-512. The COSE EDDSA API of <i>libfido2</i> is an auxiliary API with routines to convert between the different EDDSA public key types used in <i>libfido2</i> and <i>OpenSSL</i>.</p>
<p>In <i>libfido2</i>, EDDSA public keys are abstracted by the <var>eddsa_pk_t</var> type.</p>
<p>The <code>eddsa_pk_new</code>() function returns a pointer to a newly allocated, empty <var>eddsa_pk_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>eddsa_pk_free</code>() function releases the memory backing <var>*pkp</var>, where <var>*pkp</var> must have been previously allocated by <code>eddsa_pk_new</code>(). On return, <var>*pkp</var> is set to NULL. Either <var>pkp</var> or <var>*pkp</var> may be NULL, in which case <code>eddsa_pk_free</code>() is a NOP.</p>
<p>The <code>eddsa_pk_from_EVP_PKEY</code>() function fills <var>pk</var> with the contents of <var>pkey</var>. No references to <var>pkey</var> are kept.</p>
<p>The <code>eddsa_pk_from_ptr</code>() function fills <var>pk</var> with the contents of <var>ptr</var>, where <var>ptr</var> points to <var>len</var> bytes. No references to <var>ptr</var> are kept.</p>
<p>The <code>eddsa_pk_to_EVP_PKEY</code>() function converts <var>pk</var> to a newly allocated <var>EVP_PKEY</var> type with a reference count of 1. No internal references to the returned pointer are kept. If an error occurs, <code>eddsa_pk_to_EVP_PKEY</code>() returns NULL.</p> <h2>RETURN VALUES</h2>
<p>The <code>eddsa_pk_from_EVP_PKEY</code>() and <code>eddsa_pk_from_ptr</code>() functions return <code>FIDO_OK</code> on success. On error, a different error code defined in <code>&lt;fido/err.h&gt;</code> is returned.</p> <h2>SEE ALSO</h2>
<p>es256_pk_new(3), es384_pk_new(3), fido_assert_verify(3), fido_cred_pubkey_ptr(3), rs256_pk_new(3)</p>
