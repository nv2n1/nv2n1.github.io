---
title: "fido_cred_clientdata_hash_ptr(3)"
name: "fido_cred_clientdata_hash_ptr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_cred_clientdata_hash_ptr/"
description: "fido_cred_clientdata_hash_ptr – FIDO2 credential API"
---

<p><code>fido_cred_new</code>, <code>fido_cred_free</code>, <code>fido_cred_payment</code>, <code>fido_cred_pin_minlen</code>, <code>fido_cred_prot</code>, <code>fido_cred_fmt</code>, <code>fido_cred_rp_id</code>, <code>fido_cred_rp_name</code>, <code>fido_cred_user_name</code>, <code>fido_cred_display_name</code>, <code>fido_cred_authdata_ptr</code>, <code>fido_cred_authdata_raw_ptr</code>, <code>fido_cred_clientdata_hash_ptr</code>, <code>fido_cred_id_ptr</code>, <code>fido_cred_aaguid_ptr</code>, <code>fido_cred_hmac_secret_ptr</code>, <code>fido_cred_largeblob_key_ptr</code>, <code>fido_cred_pubkey_ptr</code>, <code>fido_cred_sig_ptr</code>, <code>fido_cred_user_id_ptr</code>, <code>fido_cred_x5c_list_count</code>, <code>fido_cred_x5c_list_ptr</code>, <code>fido_cred_x5c_ptr</code>, <code>fido_cred_attstmt_ptr</code>, <code>fido_cred_authdata_len</code>, <code>fido_cred_authdata_raw_len</code>, <code>fido_cred_clientdata_hash_len</code>, <code>fido_cred_id_len</code>, <code>fido_cred_aaguid_len</code>, <code>fido_cred_hmac_secret_len</code>, <code>fido_cred_largeblob_key_len</code>, <code>fido_cred_pubkey_len</code>, <code>fido_cred_sig_len</code>, <code>fido_cred_user_id_len</code>, <code>fido_cred_x5c_list_len</code>, <code>fido_cred_x5c_len</code>, <code>fido_cred_attstmt_len</code>, <code>fido_cred_entattest</code>, <code>fido_cred_type</code>, <code>fido_cred_flags</code>, <code>fido_cred_sigcount</code> – FIDO2 credential API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
fido_cred_t *
fido_cred_new(void);
void
fido_cred_free(fido_cred_t **cred_p);
bool
fido_cred_payment(const fido_cred_t *cred);
size_t
fido_cred_pin_minlen(const fido_cred_t *cred);
int
fido_cred_prot(const fido_cred_t *cred);
const char *
fido_cred_fmt(const fido_cred_t *cred);
const char *
fido_cred_rp_id(const fido_cred_t *cred);
const char *
fido_cred_rp_name(const fido_cred_t *cred);
const char *
fido_cred_user_name(const fido_cred_t *cred);
const char *
fido_cred_display_name(const fido_cred_t *cred);
const unsigned char *
fido_cred_authdata_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_authdata_raw_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_clientdata_hash_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_id_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_aaguid_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_hmac_secret_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_largeblob_key_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_pubkey_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_sig_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_user_id_ptr(const fido_cred_t *cred);
size_t
fido_cred_x5c_list_count(const fido_cred_t *cred);
const unsigned char *
fido_cred_x5c_list_ptr(const fido_cred_t *cred, size_t idx);
const unsigned char *
fido_cred_x5c_ptr(const fido_cred_t *cred);
const unsigned char *
fido_cred_attstmt_ptr(const fido_cred_t *cred);
size_t
fido_cred_authdata_len(const fido_cred_t *cred);
size_t
fido_cred_authdata_raw_len(const fido_cred_t *cred);
size_t
fido_cred_clientdata_hash_len(const fido_cred_t *cred);
size_t
fido_cred_id_len(const fido_cred_t *cred);
size_t
fido_cred_aaguid_len(const fido_cred_t *cred);
size_t
fido_cred_hmac_secret_len(const fido_cred_t *cred);
size_t
fido_cred_largeblob_key_len(const fido_cred_t *cred);
size_t
fido_cred_pubkey_len(const fido_cred_t *cred);
size_t
fido_cred_sig_len(const fido_cred_t *cred);
size_t
fido_cred_user_id_len(const fido_cred_t *cred);
size_t
fido_cred_x5c_list_len(const fido_cred_t *cred, size_t idx);
size_t
fido_cred_x5c_len(const fido_cred_t *cred);
size_t
fido_cred_attstmt_len(const fido_cred_t *cred);
bool
fido_cred_entattest(const fido_cred_t *cred);
int
fido_cred_type(const fido_cred_t *cred);
uint8_t
fido_cred_flags(const fido_cred_t *cred);
uint32_t
fido_cred_sigcount(const fido_cred_t *cred);</code></pre><h2>DESCRIPTION</h2>
<p>FIDO2 credentials are abstracted in <i>libfido2</i> by the <var>fido_cred_t</var> type. The functions described in this page allow a <var>fido_cred_t</var> type to be allocated, deallocated, and inspected. For other operations on <var>fido_cred_t</var>, please refer to fido_cred_set_authdata(3), fido_cred_exclude(3), fido_cred_verify(3), and fido_dev_make_cred(3).</p>
<p>The <code>fido_cred_new</code>() function returns a pointer to a newly allocated, empty <var>fido_cred_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_cred_free</code>() function releases the memory backing <var>*cred_p</var>, where <var>*cred_p</var> must have been previously allocated by <code>fido_cred_new</code>(). On return, <var>*cred_p</var> is set to NULL. Either <var>cred_p</var> or <var>*cred_p</var> may be NULL, in which case <code>fido_cred_free</code>() is a NOP.</p>
<p>If the CTAP 2.2 <code>FIDO_EXT_PAYMENT</code> extension is enabled on <var>cred</var>, then the <code>fido_cred_payment</code>() function returns <code>true</code>. Since the extension has no output, the <code>fido_cred_payment</code>() function is only useful if <var>cred</var> was retrieved via fido_credman_rk(3).</p>
<p>If the CTAP 2.1 <code>FIDO_EXT_MINPINLEN</code> extension is enabled on <var>cred</var>, then the <code>fido_cred_pin_minlen</code>() function returns the minimum PIN length of <var>cred</var>. Otherwise, <code>fido_cred_pin_minlen</code>() returns zero. See fido_cred_set_pin_minlen(3) on how to enable this extension.</p>
<p>If the CTAP 2.1 <code>FIDO_EXT_CRED_PROTECT</code> extension is enabled on <var>cred</var>, then the <code>fido_cred_prot</code>() function returns the protection of <var>cred</var>. Otherwise, <code>fido_cred_prot</code>() returns zero. See fido_cred_set_prot(3) for the protection policies understood by <i>libfido2</i>.</p>
<p>The <code>fido_cred_fmt</code>() function returns a pointer to a NUL-terminated string containing the attestation statement format identifier of <var>cred</var>, or NULL if <var>cred</var> does not have a format set.</p>
<p>The <code>fido_cred_rp_id</code>(), <code>fido_cred_rp_name</code>(), <code>fido_cred_user_name</code>(), and <code>fido_cred_display_name</code>() functions return pointers to NUL-terminated strings holding the relying party ID, relying party name, user name, and user display name attributes of <var>cred</var>, or NULL if the respective entry is not set.</p>
<p>The <code>fido_cred_authdata_ptr</code>(), <code>fido_cred_authdata_raw_ptr</code>(), <code>fido_cred_clientdata_hash_ptr</code>(), <code>fido_cred_id_ptr</code>(), <code>fido_cred_aaguid_ptr</code>(), <code>fido_cred_largeblob_key_ptr</code>(), <code>fido_cred_pubkey_ptr</code>(), <code>fido_cred_sig_ptr</code>(), <code>fido_cred_user_id_ptr</code>(), <code>fido_cred_x5c_ptr</code>(), and <code>fido_cred_attstmt_ptr</code>() functions return pointers to the CBOR-encoded and raw authenticator data, client data hash, ID, authenticator attestation GUID, “largeBlobKey”, public key, signature, user ID, x509 leaf certificate, and attestation statement parts of <var>cred</var>, or NULL if the respective entry is not set.</p>
<p>The <code>fido_cred_hmac_secret_ptr</code>() function returns a pointer to the hmac-secret attribute of <var>cred</var>. The HMAC Secret MC Extension (hmac-secret-mc) is a CTAP 2.2 extension. Note that the resulting hmac-secret varies according to whether user verification was performed by the authenticator.</p>
<p>The <code>fido_cred_authdata_len</code>(), <code>fido_cred_authdata_raw_len</code>(), <code>fido_cred_clientdata_hash_len</code>(), <code>fido_cred_id_len</code>(), <code>fido_cred_aaguid_len</code>(), <code>fido_cred_hmac_secret_len</code>(), <code>fido_cred_largeblob_key_len</code>(), <code>fido_cred_pubkey_len</code>(), <code>fido_cred_sig_len</code>(), <code>fido_cred_user_id_len</code>(), <code>fido_cred_x5c_len</code>(), and <code>fido_cred_attstmt_len</code>() functions return the length of the given attribute.</p>
<p>The <code>fido_cred_x5c_list_count</code>() function returns the length of the x509 certificate chain in <var>cred</var> and the <code>fido_cred_x5c_list_ptr</code>() and <code>fido_cred_x5c_list_len</code>() functions return a pointer to and length of the x509 certificate at index <var>idx</var> respectively. Please note that the leaf certificate has an <var>idx</var> (index) value of 0 and calling <code>fido_cred_x5c_list_ptr</code>(<var>cred</var>, <var>0</var>) and <code>fido_cred_x5c_list_len</code>(<var>cred</var>, <var>0</var>) is equivalent to <code>fido_cred_x5c_ptr</code>(<var>cred</var>) and <code>fido_cred_x5c_len</code>(<var>cred</var>) respectively. If <var>idx</var> exceeds the return value of <code>fido_cred_x5c_list_count</code>(), <code>fido_cred_x5c_list_ptr</code>() returns NULL and <code>fido_cred_x5c_list_len</code>() returns 0.</p>
<p>The authenticator data, x509 certificate, and signature parts of a credential are typically passed to a FIDO2 server for verification.</p>
<p>The <code>fido_cred_entattest</code>() function returns <code>true</code> if an enterprise attestation was returned for <var>cred</var>.</p>
<p>The <code>fido_cred_type</code>() function returns the COSE algorithm of <var>cred</var>.</p>
<p>The <code>fido_cred_flags</code>() function returns the authenticator data flags of <var>cred</var>.</p>
<p>The <code>fido_cred_sigcount</code>() function returns the authenticator data signature counter of <var>cred</var>.</p> <h2>RETURN VALUES</h2>
<p>The authenticator data returned by <code>fido_cred_authdata_ptr</code>() is a CBOR-encoded byte string, as obtained from the authenticator. To obtain the decoded byte string, use <code>fido_cred_authdata_raw_ptr</code>().</p>
<p>If not NULL, pointers returned by <code>fido_cred_fmt</code>(), <code>fido_cred_authdata_ptr</code>(), <code>fido_cred_clientdata_hash_ptr</code>(), <code>fido_cred_id_ptr</code>(), <code>fido_cred_aaguid_ptr</code>(), <code>fido_cred_largeblob_key_ptr</code>(), <code>fido_cred_pubkey_ptr</code>(), <code>fido_cred_sig_ptr</code>(), and <code>fido_cred_x5c_ptr</code>() are guaranteed to exist until any API function that takes <var>cred</var> without the <i>const</i> qualifier is invoked.</p> <h2>SEE ALSO</h2>
<p>fido_cred_exclude(3), fido_cred_set_authdata(3), fido_cred_set_pin_minlen(3), fido_cred_set_prot(3), fido_cred_verify(3), fido_credman_metadata_new(3), fido_credman_rk(3), fido_dev_largeblob_get(3), fido_dev_make_cred(3)</p>
