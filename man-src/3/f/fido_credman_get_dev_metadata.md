---
title: "fido_credman_get_dev_metadata(3)"
name: "fido_credman_get_dev_metadata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_credman_get_dev_metadata/"
description: "fido_credman_get_dev_metadata – FIDO2 credential management API"
---

<p><code>fido_credman_metadata_new</code>, <code>fido_credman_rk_new</code>, <code>fido_credman_rp_new</code>, <code>fido_credman_metadata_free</code>, <code>fido_credman_rk_free</code>, <code>fido_credman_rp_free</code>, <code>fido_credman_rk_existing</code>, <code>fido_credman_rk_remaining</code>, <code>fido_credman_rk</code>, <code>fido_credman_rk_count</code>, <code>fido_credman_rp_id</code>, <code>fido_credman_rp_name</code>, <code>fido_credman_rp_count</code>, <code>fido_credman_rp_id_hash_ptr</code>, <code>fido_credman_rp_id_hash_len</code>, <code>fido_credman_get_dev_metadata</code>, <code>fido_credman_get_dev_rk</code>, <code>fido_credman_set_dev_rk</code>, <code>fido_credman_del_dev_rk</code>, <code>fido_credman_get_dev_rp</code> – FIDO2 credential management API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
#include &lt;fido/credman.h&gt;
fido_credman_metadata_t *
fido_credman_metadata_new(void);
fido_credman_rk_t *
fido_credman_rk_new(void);
fido_credman_rp_t *
fido_credman_rp_new(void);
void
fido_credman_metadata_free(fido_credman_metadata_t **metadata_p);
void
fido_credman_rk_free(fido_credman_rk_t **rk_p);
void
fido_credman_rp_free(fido_credman_rp_t **rp_p);
uint64_t
fido_credman_rk_existing(const fido_credman_metadata_t *metadata);
uint64_t
fido_credman_rk_remaining(const fido_credman_metadata_t *metadata);
const fido_cred_t *
fido_credman_rk(const fido_credman_rk_t *rk, size_t idx);
size_t
fido_credman_rk_count(const fido_credman_rk_t *rk);
const char *
fido_credman_rp_id(const fido_credman_rp_t *rp, size_t idx);
const char *
fido_credman_rp_name(const fido_credman_rp_t *rp, size_t idx);
size_t
fido_credman_rp_count(const fido_credman_rp_t *rp);
const unsigned char *
fido_credman_rp_id_hash_ptr(const fido_credman_rp_t *rp, size_t idx);
size_t
fido_credman_rp_id_hash_len(const fido_credman_rp_t *, size_t idx);
int
fido_credman_get_dev_metadata(fido_dev_t *dev, fido_credman_metadata_t *metadata, const char *pin);
int
fido_credman_get_dev_rk(fido_dev_t *dev, const char *rp_id, fido_credman_rk_t *rk, const char *pin);
int
fido_credman_set_dev_rk(fido_dev_t *dev, fido_cred_t *cred, const char *pin);
int
fido_credman_del_dev_rk(fido_dev_t *dev, const unsigned char *cred_id, size_t cred_id_len, const char *pin);
int
fido_credman_get_dev_rp(fido_dev_t *dev, fido_credman_rp_t *rp, const char *pin);</code></pre><h2>DESCRIPTION</h2>
<p>The credential management API of <i>libfido2</i> allows resident credentials on a FIDO2 authenticator to be listed, inspected, modified, and removed. Please note that not all FIDO2 authenticators support credential management. To obtain information on what an authenticator supports, please refer to fido_cbor_info_new(3).</p>
<p>The <var>fido_credman_metadata_t</var> type abstracts credential management metadata.</p>
<p>The <code>fido_credman_metadata_new</code>() function returns a pointer to a newly allocated, empty <var>fido_credman_metadata_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_credman_metadata_free</code>() function releases the memory backing <var>*metadata_p</var>, where <var>*metadata_p</var> must have been previously allocated by <code>fido_credman_metadata_new</code>(). On return, <var>*metadata_p</var> is set to NULL. Either <var>metadata_p</var> or <var>*metadata_p</var> may be NULL, in which case <code>fido_credman_metadata_free</code>() is a NOP.</p>
<p>The <code>fido_credman_get_dev_metadata</code>() function populates <var>metadata</var> with information retrieved from <var>dev</var>. A valid <var>pin</var> must be provided.</p>
<p>The <code>fido_credman_rk_existing</code>() function inspects <var>metadata</var> and returns the number of resident credentials on the authenticator. The <code>fido_credman_rk_remaining</code>() function inspects <var>metadata</var> and returns the estimated number of resident credentials that can be created on the authenticator.</p>
<p>The <var>fido_credman_rk_t</var> type abstracts the set of resident credentials belonging to a given relying party.</p>
<p>The <code>fido_credman_rk_new</code>() function returns a pointer to a newly allocated, empty <var>fido_credman_rk_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_credman_rk_free</code>() function releases the memory backing <var>*rk_p</var>, where <var>*rk_p</var> must have been previously allocated by <code>fido_credman_rk_new</code>(). On return, <var>*rk_p</var> is set to NULL. Either <var>rk_p</var> or <var>*rk_p</var> may be NULL, in which case <code>fido_credman_rk_free</code>() is a NOP.</p>
<p>The <code>fido_credman_get_dev_rk</code>() function populates <var>rk</var> with the set of resident credentials belonging to <var>rp_id</var> in <var>dev</var>. A valid <var>pin</var> must be provided.</p>
<p>The <code>fido_credman_rk_count</code>() function returns the number of resident credentials in <var>rk</var>. The <code>fido_credman_rk</code>() function returns a pointer to the credential at index <var>idx</var> in <var>rk</var>. Please note that the first credential in <var>rk</var> has an <var>idx</var> (index) value of 0.</p>
<p>The <code>fido_credman_set_dev_rk</code>() function updates the credential pointed to by <var>cred</var> in <var>dev</var>. The credential id and user id attributes of <var>cred</var> must be set. See fido_cred_set_id(3) and fido_cred_set_user(3) for details. Only a credential's user attributes (name, display name) may be updated at this time.</p>
<p>The <code>fido_credman_del_dev_rk</code>() function deletes the resident credential identified by <var>cred_id</var> from <var>dev</var>, where <var>cred_id</var> points to <var>cred_id_len</var> bytes. A valid <var>pin</var> must be provided.</p>
<p>The <var>fido_credman_rp_t</var> type abstracts information about a relying party.</p>
<p>The <code>fido_credman_rp_new</code>() function returns a pointer to a newly allocated, empty <var>fido_credman_rp_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_credman_rp_free</code>() function releases the memory backing <var>*rp_p</var>, where <var>*rp_p</var> must have been previously allocated by <code>fido_credman_rp_new</code>(). On return, <var>*rp_p</var> is set to NULL. Either <var>rp_p</var> or <var>*rp_p</var> may be NULL, in which case <code>fido_credman_rp_free</code>() is a NOP.</p>
<p>The <code>fido_credman_get_dev_rp</code>() function populates <var>rp</var> with information about relying parties with resident credentials in <var>dev</var>. A valid <var>pin</var> must be provided.</p>
<p>The <code>fido_credman_rp_count</code>() function returns the number of relying parties in <var>rp</var>.</p>
<p>The <code>fido_credman_rp_id</code>() and <code>fido_credman_rp_name</code>() functions return pointers to the id and name of relying party <var>idx</var> in <var>rp</var>. If not NULL, the values returned by these functions point to NUL-terminated UTF-8 strings. Please note that the first relying party in <var>rp</var> has an <var>idx</var> (index) value of 0.</p>
<p>The <code>fido_credman_rp_id_hash_ptr</code>() function returns a pointer to the hashed id of relying party <var>idx</var> in <var>rp</var>. The corresponding length can be obtained by <code>fido_credman_rp_id_hash_len</code>(). Please note that the first relying party in <var>rp</var> has an <var>idx</var> (index) value of 0.</p> <h2>RETURN VALUES</h2>
<p>The <code>fido_credman_get_dev_metadata</code>(), <code>fido_credman_get_dev_rk</code>(), <code>fido_credman_set_dev_rk</code>(), <code>fido_credman_del_dev_rk</code>(), and <code>fido_credman_get_dev_rp</code>() functions return <code>FIDO_OK</code> on success. On error, a different error code defined in <code>&lt;fido/err.h&gt;</code> is returned. Functions returning pointers are not guaranteed to succeed, and should have their return values checked for NULL.</p> <h2>SEE ALSO</h2>
<p>fido_cbor_info_new(3), fido_cred_new(3), fido_dev_supports_credman(3)</p> <h2>CAVEATS</h2>
<p>Resident credentials are called “discoverable credentials” in CTAP 2.1.</p>
