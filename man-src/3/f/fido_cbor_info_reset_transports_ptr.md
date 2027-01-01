---
title: "fido_cbor_info_reset_transports_ptr(3)"
name: "fido_cbor_info_reset_transports_ptr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_cbor_info_reset_transports_ptr/"
description: "fido_cbor_info_reset_transports_ptr – FIDO2 CBOR Info API"
---

<p><code>fido_cbor_info_new</code>, <code>fido_cbor_info_free</code>, <code>fido_dev_get_cbor_info</code>, <code>fido_cbor_info_decrypt</code>, <code>fido_cbor_info_aaguid_ptr</code>, <code>fido_cbor_info_attfmts_ptr</code>, <code>fido_cbor_info_encid_ptr</code>, <code>fido_cbor_info_id_ptr</code>, <code>fido_cbor_info_encstate_ptr</code>, <code>fido_cbor_info_state_ptr</code>, <code>fido_cbor_info_extensions_ptr</code>, <code>fido_cbor_info_pin_policy_url_ptr</code>, <code>fido_cbor_info_protocols_ptr</code>, <code>fido_cbor_info_reset_transports_ptr</code>, <code>fido_cbor_info_transports_ptr</code>, <code>fido_cbor_info_versions_ptr</code>, <code>fido_cbor_info_options_name_ptr</code>, <code>fido_cbor_info_options_value_ptr</code>, <code>fido_cbor_info_algorithm_type</code>, <code>fido_cbor_info_algorithm_cose</code>, <code>fido_cbor_info_algorithm_count</code>, <code>fido_cbor_info_certs_name_ptr</code>, <code>fido_cbor_info_certs_value_ptr</code>, <code>fido_cbor_info_certs_len</code>, <code>fido_cbor_info_cfgcmds_ptr</code>, <code>fido_cbor_info_cfgcmds_len</code>, <code>fido_cbor_info_aaguid_len</code>, <code>fido_cbor_info_attfmts_len</code>, <code>fido_cbor_info_encid_len</code>, <code>fido_cbor_info_id_len</code>, <code>fido_cbor_info_encstate_len</code>, <code>fido_cbor_info_state_len</code>, <code>fido_cbor_info_extensions_len</code>, <code>fido_cbor_info_pin_policy_url_len</code>, <code>fido_cbor_info_protocols_len</code>, <code>fido_cbor_info_reset_transports_len</code>, <code>fido_cbor_info_transports_len</code>, <code>fido_cbor_info_versions_len</code>, <code>fido_cbor_info_options_len</code>, <code>fido_cbor_info_long_touch_reset</code>, <code>fido_cbor_info_maxmsgsiz</code>, <code>fido_cbor_info_maxcredbloblen</code>, <code>fido_cbor_info_maxcredcntlst</code>, <code>fido_cbor_info_maxcredidlen</code>, <code>fido_cbor_info_maxlargeblob</code>, <code>fido_cbor_info_maxrpid_minpinlen</code>, <code>fido_cbor_info_maxpinlen</code>, <code>fido_cbor_info_minpinlen</code>, <code>fido_cbor_info_pin_policy</code>, <code>fido_cbor_info_fwversion</code>, <code>fido_cbor_info_uv_attempts</code>, <code>fido_cbor_info_uv_modality</code>, <code>fido_cbor_info_uv_count_since_pin</code>, <code>fido_cbor_info_rk_remaining</code>, <code>fido_cbor_info_new_pin_required</code> – FIDO2 CBOR Info API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
fido_cbor_info_t *
fido_cbor_info_new(void);
void
fido_cbor_info_free(fido_cbor_info_t **ci_p);
int
fido_dev_get_cbor_info(fido_dev_t *dev, fido_cbor_info_t *ci);
int
fido_cbor_info_decrypt(fido_cbor_info_t *ci, const unsigned char *ppuat, size_t ppuat_len);
const unsigned char *
fido_cbor_info_aaguid_ptr(const fido_cbor_info_t *ci);
char **
fido_cbor_info_attfmts_ptr(const fido_cbor_info_t *ci);
const uint8_t *
fido_cbor_info_cfgcmds_ptr(const fido_cbor_info_t *ci);
const unsigned char *
fido_cbor_info_encid_ptr(const fido_cbor_info_t *ci);
const unsigned char *
fido_cbor_info_id_ptr(const fido_cbor_info_t *ci);
const unsigned char *
fido_cbor_info_encstate_ptr(const fido_cbor_info_t *ci);
const unsigned char *
fido_cbor_info_state_ptr(const fido_cbor_info_t *ci);
char **
fido_cbor_info_extensions_ptr(const fido_cbor_info_t *ci);
const unsigned char *
fido_cbor_info_pin_policy_url_ptr(const fido_cbor_info_t *ci);
const uint8_t *
fido_cbor_info_protocols_ptr(const fido_cbor_info_t *ci);
char **
fido_cbor_info_reset_transports_ptr(const fido_cbor_info_t *ci);
char **
fido_cbor_info_transports_ptr(const fido_cbor_info_t *ci);
char **
fido_cbor_info_versions_ptr(const fido_cbor_info_t *ci);
char **
fido_cbor_info_options_name_ptr(const fido_cbor_info_t *ci);
const bool *
fido_cbor_info_options_value_ptr(const fido_cbor_info_t *ci);
const char *
fido_cbor_info_algorithm_type(const fido_cbor_info_t *ci, size_t idx);
int
fido_cbor_info_algorithm_cose(const fido_cbor_info_t *ci, size_t idx);
size_t
fido_cbor_info_algorithm_count(const fido_cbor_info_t *ci);
char **
fido_cbor_info_certs_name_ptr(const fido_cbor_info_t *ci);
const uint64_t *
fido_cbor_info_certs_value_ptr(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_certs_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_aaguid_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_attfmts_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_cfgcmds_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_encid_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_id_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_encstate_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_state_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_extensions_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_pin_policy_url_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_protocols_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_reset_transports_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_transports_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_versions_len(const fido_cbor_info_t *ci);
size_t
fido_cbor_info_options_len(const fido_cbor_info_t *ci);
bool
fido_cbor_info_long_touch_reset(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_maxmsgsiz(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_maxcredbloblen(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_maxcredcntlst(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_maxcredidlen(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_maxlargeblob(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_maxrpid_minpinlen(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_maxpinlen(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_minpinlen(const fido_cbor_info_t *ci);
int
fido_cbor_info_pin_policy(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_fwversion(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_uv_attempts(const fido_cbor_info_t *ci);
uint64_t
fido_cbor_info_uv_modality(const fido_cbor_info_t *ci);
int64_t
fido_cbor_info_uv_count_since_pin(const fido_cbor_info_t *ci);
int64_t
fido_cbor_info_rk_remaining(const fido_cbor_info_t *ci);
bool
fido_cbor_info_new_pin_required(const fido_cbor_info_t *ci);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_cbor_info_new</code>() function returns a pointer to a newly allocated, empty <var>fido_cbor_info_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_cbor_info_free</code>() function releases the memory backing <var>*ci_p</var>, where <var>*ci_p</var> must have been previously allocated by <code>fido_cbor_info_new</code>(). On return, <var>*ci_p</var> is set to NULL. Either <var>ci_p</var> or <var>*ci_p</var> may be NULL, in which case <code>fido_cbor_info_free</code>() is a NOP.</p>
<p>The <code>fido_dev_get_cbor_info</code>() function transmits a <code>CTAP_CBOR_GETINFO</code> command to <var>dev</var> and fills <var>ci</var> with attributes retrieved from the command's response. The <code>fido_dev_get_cbor_info</code>() function may block.</p>
<p>The <code>fido_cbor_info_decrypt</code>() function decrypts the encrypted fields of <var>ci</var> using the persistent PIN/UV Auth token referenced by <var>ppuat</var>, which must point to at least <var>ppuat_len</var> bytes.</p>
<p>The <code>fido_cbor_info_aaguid_ptr</code>(), <code>fido_cbor_info_attfmts_ptr</code>(), <code>fido_cbor_info_cfgcmds_ptr</code>(), <code>fido_cbor_info_encid_ptr</code>(), <code>fido_cbor_info_id_ptr</code>(), <code>fido_cbor_info_encstate_ptr</code>(), <code>fido_cbor_info_state_ptr</code>(), <code>fido_cbor_info_extensions_ptr</code>(), <code>fido_cbor_info_pin_policy_url_ptr</code>(), <code>fido_cbor_info_protocols_ptr</code>(), <code>fido_cbor_info_reset_transports_ptr</code>(), <code>fido_cbor_info_transports_ptr</code>(), and <code>fido_cbor_info_versions_ptr</code>() functions return pointers to the authenticator attestation GUID, supported attestation formats, supported authenticator config commands, encrypted identifier, decrypted identifier, encrypted credential store state, decrypted credential store state, supported extensions, PIN complexity policy URL, PIN protocol, transports for authenticator reset, transports, and CTAP version strings of <var>ci</var>. The corresponding length of a given attribute can be obtained by <code>fido_cbor_info_aaguid_len</code>(), <code>fido_cbor_info_attfmts_len</code>(), <code>fido_cbor_info_cfgcmds_len</code>(), <code>fido_cbor_info_encid_len</code>(), <code>fido_cbor_info_id_len</code>(), <code>fido_cbor_info_encstate_len</code>(), <code>fido_cbor_info_state_len</code>(), <code>fido_cbor_info_extensions_len</code>(), <code>fido_cbor_info_pin_policy_url_len</code>(), <code>fido_cbor_info_protocols_len</code>(), <code>fido_cbor_info_reset_transports_len</code>(), <code>fido_cbor_info_transports_len</code>(), or <code>fido_cbor_info_versions_len</code>(). The supported attestation formats, encrypted identifier, PIN complexity policy URL, and transports for authenticator reset attributes are CTAP 2.2 additions. The supported authenticator config commands and encrypted credential store state attributes are CTAP 2.3 additions.</p>
<p>The <code>fido_cbor_info_options_name_ptr</code>() and <code>fido_cbor_info_options_value_ptr</code>() functions return pointers to the array of option names and their respective values in <var>ci</var>. The length of the options array is returned by <code>fido_cbor_info_options_len</code>().</p>
<p>The <code>fido_cbor_info_algorithm_count</code>() function returns the number of supported algorithms in <var>ci</var>. The <code>fido_cbor_info_algorithm_cose</code>() function returns the COSE identifier of algorithm <var>idx</var> in <var>ci</var>, or 0 if the COSE identifier is unknown or unset. The <code>fido_cbor_info_algorithm_type</code>() function returns the type of algorithm <var>idx</var> in <var>ci</var>, or NULL if the type is unset. Please note that the first algorithm in <var>ci</var> has an <var>idx</var> (index) value of 0.</p>
<p>The <code>fido_cbor_info_certs_name_ptr</code>() and <code>fido_cbor_info_certs_value_ptr</code>() functions return pointers to the array of certification names and their respective values in <var>ci</var>. The length of the certifications array is returned by <code>fido_cbor_info_certs_len</code>().</p>
<p>The <code>fido_cbor_info_maxmsgsiz</code>() function returns the maximum message size attribute of <var>ci</var>.</p>
<p>The <code>fido_cbor_info_maxcredbloblen</code>() function returns the maximum “credBlob” length in bytes supported by the authenticator as reported in <var>ci</var>.</p>
<p>The <code>fido_cbor_info_maxcredcntlst</code>() function returns the maximum supported number of credentials in a single credential ID list as reported in <var>ci</var>.</p>
<p>The <code>fido_cbor_info_maxcredidlen</code>() function returns the maximum supported length of a credential ID as reported in <var>ci</var>.</p>
<p>The <code>fido_cbor_info_maxrpid_minpinlen</code>() function returns the maximum number of RP IDs that may be passed to fido_dev_set_pin_minlen_rpid(3), as reported in <var>ci</var>. The minimum PIN length attribute is a CTAP 2.1 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_maxrpid_minpinlen</code>() function returns zero.</p>
<p>The <code>fido_cbor_info_maxlargeblob</code>() function returns the maximum length in bytes of an authenticator's serialized largeBlob array as reported in <var>ci</var>.</p>
<p>The <code>fido_cbor_info_maxpinlen</code>() function returns the maximum PIN length enforced by the authenticator as reported in <var>ci</var>. The maximum PIN length attribute is a CTAP 2.2 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_maxpinlen</code>() function returns zero.</p>
<p>The <code>fido_cbor_info_minpinlen</code>() function returns the minimum PIN length enforced by the authenticator as reported in <var>ci</var>. The minimum PIN length attribute is a CTAP 2.1 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_minpinlen</code>() function returns zero.</p>
<p>The <code>fido_cbor_info_pin_policy</code>() function returns information about whether an additional PIN complexity policy is enforced by the authenticator, as reported by <var>ci.</var> The PIN complexity policy attribute is a CTAP 2.2 addition. The value is 1 if an additional policy is enforced, 0 if no such policy is enforced, or -1 if the feature is not supported by the authenticator.</p>
<p>The <code>fido_cbor_info_fwversion</code>() function returns the firmware version attribute of <var>ci</var>.</p>
<p>The <code>fido_cbor_info_uv_attempts</code>() function returns the number of UV attempts that the platform may attempt before falling back to PIN authentication. If 1, then all fido_dev_get_uv_retry_count(3) retries are handled internally by the authenticator and the platform may only attempt non-PIN UV once. The UV attempts attribute is a CTAP 2.1 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_uv_attempts</code>() function returns zero.</p>
<p>The <code>fido_cbor_info_uv_count_since_pin</code>() function returns the number of built-in UV operations since the last PIN entry. The UV count since last PIN entry attribute is a CTAP 2.2 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_uv_count_since_pin</code>() function returns -1.</p>
<p>The <code>fido_cbor_info_uv_modality</code>() function returns a bitmask representing different UV modes supported by the authenticator, as defined in the FIDO Registry of Predefined Values and reported in <var>ci</var>. See the <i>FIDO_UV_MODE_*</i> definitions in <code>&lt;fido/param.h&gt;</code> for the set of values defined by libfido2 and a brief description of each. The UV modality attribute is a CTAP 2.1 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_uv_modality</code>() function returns zero.</p>
<p>The <code>fido_cbor_info_rk_remaining</code>() function returns the estimated number of additional resident/discoverable credentials that can be stored on the authenticator as reported in <var>ci</var>. The estimated number of remaining resident credentials is a CTAP 2.1 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_rk_remaining</code>() function returns -1.</p>
<p>The <code>fido_cbor_info_new_pin_required</code>() function returns whether a new PIN is required by the authenticator as reported in <var>ci</var>. If <code>fido_cbor_info_new_pin_required</code>() returns true, operations requiring PIN authentication will fail until a new PIN is set on the authenticator. The fido_dev_set_pin(3) function can be used to set a new PIN.</p>
<p>The <code>fido_cbor_info_long_touch_reset</code>() function returns true if a long touch is required to reset the authenticator. The long touch for reset attribute is a CTAP 2.2 addition. If the attribute is not advertised by the authenticator, the <code>fido_cbor_info_long_touch_reset</code>() function returns false.</p>
<p>A complete example of how to use these functions can be found in the example/info.c file shipped with <i>libfido2</i>.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_dev_get_cbor_info</code>() and <code>fido_cbor_info_decrypt</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p>
<p>The <code>fido_cbor_info_aaguid_ptr</code>(), <code>fido_cbor_info_encid_ptr</code>(), <code>fido_cbor_info_encstate_ptr</code>(), <code>fido_cbor_info_extensions_ptr</code>(), <code>fido_cbor_info_protocols_ptr</code>(), <code>fido_cbor_info_transports_ptr</code>(), <code>fido_cbor_info_versions_ptr</code>(), <code>fido_cbor_info_options_name_ptr</code>(), and <code>fido_cbor_info_options_value_ptr</code>() functions return NULL if the respective field in <var>ci</var> is absent. If not NULL, returned pointers are guaranteed to exist until any API function that takes <var>ci</var> without the <i>const</i> qualifier is invoked.</p> <h2>SEE ALSO</h2>
<p>fido_dev_get_puat(3), fido_dev_get_uv_retry_count(3), fido_dev_open(3), fido_dev_set_pin(3), fido_dev_set_pin_minlen_rpid(3)</p>
<p><cite>FIDO Registry of Predefined Values, <a href="https://fidoalliance.org/specs/common-specs/fido-registry-v2.2-rd-20210525.html">https://fidoalliance.org/specs/common-specs/fido-registry-v2.2-rd-20210525.html</a>, FIDO Alliance, 2021-05-25, Review Draft, Version 2.2.</cite></p>
