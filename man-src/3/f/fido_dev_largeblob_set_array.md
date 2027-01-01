---
title: "fido_dev_largeblob_set_array(3)"
name: "fido_dev_largeblob_set_array"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_largeblob_set_array/"
description: "fido_dev_largeblob_get, fido_dev_largeblob_set, fido_dev_largeblob_remove, fido_dev_largeblob_get_array, fido_dev_largeblob_set_array – FIDO2 large blob API"
---

<p><code>fido_dev_largeblob_get</code>, <code>fido_dev_largeblob_set</code>, <code>fido_dev_largeblob_remove</code>, <code>fido_dev_largeblob_get_array</code>, <code>fido_dev_largeblob_set_array</code> – FIDO2 large blob API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_largeblob_get(fido_dev_t *dev, const unsigned char *key_ptr, size_t key_len, unsigned char **blob_ptr, size_t *blob_len);
int
fido_dev_largeblob_set(fido_dev_t *dev, const unsigned char *key_ptr, size_t key_len, const unsigned char *blob_ptr, size_t blob_len, const char *pin);
int
fido_dev_largeblob_remove(fido_dev_t *dev, const unsigned char *key_ptr, size_t key_len, const char *pin);
int
fido_dev_largeblob_get_array(fido_dev_t *dev, unsigned char **cbor_ptr, size_t *cbor_len);
int
fido_dev_largeblob_set_array(fido_dev_t *dev, const unsigned char *cbor_ptr, size_t cbor_len, const char *pin);</code></pre><h2>DESCRIPTION</h2>
<p>The “largeBlobs” API of <i>libfido2</i> allows binary blobs residing on a CTAP 2.1 authenticator to be read, written, and inspected. “largeBlobs” is a CTAP 2.1 extension.</p>
<p>“largeBlobs” are stored as elements of a CBOR array. Confidentiality is ensured by encrypting each element with a distinct, credential-bound 256-bit AES-GCM key. The array is otherwise shared between different credentials and FIDO2 relying parties.</p>
<p>Retrieval of a credential's encryption key is possible during enrollment with fido_cred_set_extensions(3) and fido_cred_largeblob_key_ptr(3), during assertion with fido_assert_set_extensions(3) and fido_assert_largeblob_key_ptr(3), or, in the case of a resident credential, via <i>libfido2's</i> credential management API.</p>
<p>The “largeBlobs” CBOR array is opaque to the authenticator. Management of the array is left at the discretion of FIDO2 clients. For further details on CTAP 2.1's “largeBlobs” extension, please refer to the CTAP 2.1 spec.</p>
<p>The <code>fido_dev_largeblob_get</code>() function retrieves the authenticator's “largeBlobs” CBOR array and, on success, returns the first blob (iterating from array index zero) that can be decrypted by <var>key_ptr</var>, where <var>key_ptr</var> points to <var>key_len</var> bytes. On success, <code>fido_dev_largeblob_get</code>() sets <var>blob_ptr</var> to the body of the decrypted blob, and <var>blob_len</var> to the length of the decrypted blob in bytes. It is the caller's responsibility to free <var>blob_ptr</var>.</p>
<p>The <code>fido_dev_largeblob_set</code>() function uses <var>key_ptr</var> to encrypt <var>blob_ptr</var> and inserts the result in the authenticator's “largeBlobs” CBOR array. Insertion happens at the end of the array if no existing element can be decrypted by <var>key_ptr</var>, or at the position of the first element (iterating from array index zero) that can be decrypted by <var>key_ptr</var>. <var>key_len</var> holds the length of <var>key_ptr</var> in bytes, and <var>blob_len</var> the length of <var>blob_ptr</var> in bytes. A <var>pin</var> or equivalent user-verification gesture is required.</p>
<p>The <code>fido_dev_largeblob_remove</code>() function retrieves the authenticator's “largeBlobs” CBOR array and, on success, drops the first blob (iterating from array index zero) that can be decrypted by <var>key_ptr</var>, where <var>key_ptr</var> points to <var>key_len</var> bytes. A <var>pin</var> or equivalent user-verification gesture is required.</p>
<p>The <code>fido_dev_largeblob_get_array</code>() function retrieves the authenticator's “largeBlobs” CBOR array and, on success, sets <var>cbor_ptr</var> to the body of the CBOR array, and <var>cbor_len</var> to its corresponding length in bytes. It is the caller's responsibility to free <var>cbor_ptr</var>.</p>
<p>Finally, the <code>fido_dev_largeblob_set_array</code>() function sets the authenticator's “largeBlobs” CBOR array to the data pointed to by <var>cbor_ptr</var>, where <var>cbor_ptr</var> points to <var>cbor_len</var> bytes. A <var>pin</var> or equivalent user-verification gesture is required.</p> <h2>RETURN VALUES</h2>
<p>The functions <code>fido_dev_largeblob_set</code>(), <code>fido_dev_largeblob_get</code>(), <code>fido_dev_largeblob_remove</code>(), <code>fido_dev_largeblob_get_array</code>(), and <code>fido_dev_largeblob_set_array</code>() return <code>FIDO_OK</code> on success. On error, an error code defined in <code>&lt;fido/err.h&gt;</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_assert_largeblob_key_len(3), fido_assert_largeblob_key_ptr(3), fido_assert_set_extensions(3), fido_cred_largeblob_key_len(3), fido_cred_largeblob_key_ptr(3), fido_cred_set_extensions(3), fido_credman_get_dev_rk(3), fido_credman_get_dev_rp(3), fido_dev_get_assert(3), fido_dev_make_cred(3)</p> <h2>CAVEATS</h2>
<p>The “largeBlobs” extension is not meant to be used to store sensitive data. When retrieved, a credential's “largeBlobs” encryption key is transmitted in the clear, and an authenticator's “largeBlobs” CBOR array can be read without user interaction or verification.</p>
