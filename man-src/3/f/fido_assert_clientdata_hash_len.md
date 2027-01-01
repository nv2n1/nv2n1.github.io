---
title: "fido_assert_clientdata_hash_len(3)"
name: "fido_assert_clientdata_hash_len"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_assert_clientdata_hash_len/"
description: "fido_assert_clientdata_hash_len – FIDO2 assertion API"
---

<p><code>fido_assert_new</code>, <code>fido_assert_free</code>, <code>fido_assert_count</code>, <code>fido_assert_rp_id</code>, <code>fido_assert_user_display_name</code>, <code>fido_assert_user_icon</code>, <code>fido_assert_user_name</code>, <code>fido_assert_authdata_ptr</code>, <code>fido_assert_authdata_raw_ptr</code>, <code>fido_assert_blob_ptr</code>, <code>fido_assert_clientdata_hash_ptr</code>, <code>fido_assert_hmac_secret_ptr</code>, <code>fido_assert_largeblob_key_ptr</code>, <code>fido_assert_user_id_ptr</code>, <code>fido_assert_sig_ptr</code>, <code>fido_assert_id_ptr</code>, <code>fido_assert_authdata_len</code>, <code>fido_assert_authdata_raw_len</code>, <code>fido_assert_blob_len</code>, <code>fido_assert_clientdata_hash_len</code>, <code>fido_assert_hmac_secret_len</code>, <code>fido_assert_largeblob_key_len</code>, <code>fido_assert_user_id_len</code>, <code>fido_assert_sig_len</code>, <code>fido_assert_id_len</code>, <code>fido_assert_sigcount</code>, <code>fido_assert_flags</code> – FIDO2 assertion API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
fido_assert_t *
fido_assert_new(void);
void
fido_assert_free(fido_assert_t **assert_p);
size_t
fido_assert_count(const fido_assert_t *assert);
const char *
fido_assert_rp_id(const fido_assert_t *assert);
const char *
fido_assert_user_display_name(const fido_assert_t *assert, size_t idx);
const char *
fido_assert_user_icon(const fido_assert_t *assert, size_t idx);
const char *
fido_assert_user_name(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_authdata_ptr(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_authdata_raw_ptr(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_clientdata_hash_ptr(const fido_assert_t *assert);
const unsigned char *
fido_assert_blob_ptr(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_hmac_secret_ptr(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_largeblob_key_ptr(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_user_id_ptr(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_sig_ptr(const fido_assert_t *assert, size_t idx);
const unsigned char *
fido_assert_id_ptr(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_authdata_len(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_authdata_raw_len(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_clientdata_hash_len(const fido_assert_t *assert);
size_t
fido_assert_blob_len(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_hmac_secret_len(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_largeblob_key_len(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_user_id_len(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_sig_len(const fido_assert_t *assert, size_t idx);
size_t
fido_assert_id_len(const fido_assert_t *assert, size_t idx);
uint32_t
fido_assert_sigcount(const fido_assert_t *assert, size_t idx);
uint8_t
fido_assert_flags(const fido_assert_t *assert, size_t idx);</code></pre><h2>DESCRIPTION</h2>
<p>A FIDO2 assertion is a collection of statements, each statement a map between a challenge, a credential, a signature, and ancillary attributes. In <i>libfido2</i>, a FIDO2 assertion is abstracted by the <var>fido_assert_t</var> type. The functions described in this page allow a <var>fido_assert_t</var> type to be allocated, deallocated, and inspected. For other operations on <var>fido_assert_t</var>, please refer to fido_assert_set_authdata(3), fido_assert_allow_cred(3), fido_assert_verify(3), and fido_dev_get_assert(3).</p>
<p>The <code>fido_assert_new</code>() function returns a pointer to a newly allocated, empty <var>fido_assert_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_assert_free</code>() function releases the memory backing <var>*assert_p</var>, where <var>*assert_p</var> must have been previously allocated by <code>fido_assert_new</code>(). On return, <var>*assert_p</var> is set to NULL. Either <var>assert_p</var> or <var>*assert_p</var> may be NULL, in which case <code>fido_assert_free</code>() is a NOP.</p>
<p>The <code>fido_assert_count</code>() function returns the number of statements in <var>assert</var>.</p>
<p>The <code>fido_assert_rp_id</code>() function returns a pointer to a NUL-terminated string holding the relying party ID of <var>assert</var>.</p>
<p>The <code>fido_assert_user_display_name</code>(), <code>fido_assert_user_icon</code>(), and <code>fido_assert_user_name</code>(), functions return pointers to the user display name, icon, and name attributes of statement <var>idx</var> in <var>assert</var>. If not NULL, the values returned by these functions point to NUL-terminated UTF-8 strings. The user display name, icon, and name attributes will typically only be returned by the authenticator if user verification was performed by the authenticator and multiple resident/discoverable credentials were involved in the assertion.</p>
<p>The <code>fido_assert_authdata_ptr</code>(), <code>fido_assert_authdata_raw_ptr</code>(), <code>fido_assert_clientdata_hash_ptr</code>(), <code>fido_assert_id_ptr</code>(), <code>fido_assert_user_id_ptr</code>(), <code>fido_assert_sig_ptr</code>(), <code>fido_assert_sigcount</code>(), and <code>fido_assert_flags</code>() functions return pointers to the CBOR-encoded and raw authenticator data, client data hash, credential ID, user ID, signature, signature count, and authenticator data flags of statement <var>idx</var> in <var>assert</var>.</p>
<p>The <code>fido_assert_hmac_secret_ptr</code>() function returns a pointer to the hmac-secret attribute of statement <var>idx</var> in <var>assert</var>. The HMAC Secret Extension (hmac-secret) is a CTAP 2.0 extension. Note that the resulting hmac-secret varies according to whether user verification was performed by the authenticator.</p>
<p>The <code>fido_assert_blob_ptr</code>() and <code>fido_assert_largeblob_key_ptr</code>() functions return pointers to the “credBlob” and “largeBlobKey” attributes of statement <var>idx</var> in <var>assert</var>. Credential Blob (credBlob) and Large Blob Key (largeBlobKey) are CTAP 2.1 extensions.</p>
<p>The <code>fido_assert_authdata_len</code>(), <code>fido_assert_authdata_raw_len</code>(), <code>fido_assert_clientdata_hash_len</code>(), <code>fido_assert_id_len</code>(), <code>fido_assert_user_id_len</code>(), <code>fido_assert_sig_len</code>(), <code>fido_assert_hmac_secret_len</code>(), <code>fido_assert_blob_len</code>(), and <code>fido_assert_largeblob_key_len</code>() functions return the length of a given attribute.</p>
<p>Please note that the first statement in <var>assert</var> has an <var>idx</var> (index) value of 0.</p>
<p>The authenticator data and signature parts of an assertion statement are typically passed to a FIDO2 server for verification.</p> <h2>RETURN VALUES</h2>
<p>The authenticator data returned by <code>fido_assert_authdata_ptr</code>() is a CBOR-encoded byte string, as obtained from the authenticator.</p>
<p>The <code>fido_assert_rp_id</code>(), <code>fido_assert_user_display_name</code>(), <code>fido_assert_user_icon</code>(), <code>fido_assert_user_name</code>(), <code>fido_assert_authdata_ptr</code>(), <code>fido_assert_clientdata_hash_ptr</code>(), <code>fido_assert_id_ptr</code>(), <code>fido_assert_user_id_ptr</code>(), <code>fido_assert_sig_ptr</code>(), <code>fido_assert_hmac_secret_ptr</code>(), <code>fido_assert_blob_ptr</code>(), and <code>fido_assert_largeblob_key_ptr</code>() functions may return NULL if the respective field in <var>assert</var> is not set. If not NULL, returned pointers are guaranteed to exist until any API function that takes <var>assert</var> without the <i>const</i> qualifier is invoked.</p> <h2>SEE ALSO</h2>
<p>fido_assert_allow_cred(3), fido_assert_set_authdata(3), fido_assert_verify(3), fido_dev_get_assert(3), fido_dev_largeblob_get(3)</p>
