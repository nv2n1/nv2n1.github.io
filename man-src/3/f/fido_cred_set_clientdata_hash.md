---
title: "fido_cred_set_clientdata_hash(3)"
name: "fido_cred_set_clientdata_hash"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_cred_set_clientdata_hash/"
description: "fido_cred_set_clientdata_hash – set parameters of a FIDO2 credential"
---

<p><code>fido_cred_set_authdata</code>, <code>fido_cred_set_authdata_raw</code>, <code>fido_cred_set_attstmt</code>, <code>fido_cred_set_attobj</code>, <code>fido_cred_set_x509</code>, <code>fido_cred_set_sig</code>, <code>fido_cred_set_id</code>, <code>fido_cred_set_clientdata</code>, <code>fido_cred_set_clientdata_hash</code>, <code>fido_cred_set_rp</code>, <code>fido_cred_set_user</code>, <code>fido_cred_set_entattest</code>, <code>fido_cred_set_extensions</code>, <code>fido_cred_set_blob</code>, <code>fido_cred_set_hmac_salt</code>, <code>fido_cred_set_hmac_secret</code>, <code>fido_cred_set_pin_minlen</code>, <code>fido_cred_set_prot</code>, <code>fido_cred_set_rk</code>, <code>fido_cred_set_uv</code>, <code>fido_cred_set_fmt</code>, <code>fido_cred_set_type</code> – set parameters of a FIDO2 credential</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
typedef enum {
	FIDO_OPT_OMIT = 0, /* use authenticator's default */
	FIDO_OPT_FALSE,    /* explicitly set option to false */
        FIDO_OPT_TRUE,     /* explicitly set option to true */
} fido_opt_t;
int
fido_cred_set_authdata(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_authdata_raw(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_attstmt(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_attobj(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_x509(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_sig(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_id(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_clientdata(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_clientdata_hash(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_rp(fido_cred_t *cred, const char *id, const char *name);
int
fido_cred_set_user(fido_cred_t *cred, const unsigned char *user_id, size_t user_id_len, const char *name, const char *display_name, const char *icon);
int
fido_cred_set_entattest(fido_cred_t *cred, int ea);
int
fido_cred_set_extensions(fido_cred_t *cred, int flags);
int
fido_cred_set_blob(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_hmac_salt(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_hmac_secret(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_set_pin_minlen(fido_cred_t *cred, size_t len);
int
fido_cred_set_prot(fido_cred_t *cred, int prot);
int
fido_cred_set_rk(fido_cred_t *cred, fido_opt_t rk);
int
fido_cred_set_uv(fido_cred_t *cred, fido_opt_t uv);
int
fido_cred_set_fmt(fido_cred_t *cred, const char *ptr);
int
fido_cred_set_type(fido_cred_t *cred, int cose_alg);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_cred_set_authdata</code> set of functions define the various parameters of a FIDO2 credential, allowing a <var>fido_cred_t</var> type to be prepared for a subsequent call to fido_dev_make_cred(3) or fido_cred_verify(3). For the complete specification of a FIDO2 credential and the format of its constituent parts, please refer to the Web Authentication (webauthn) standard.</p>
<p>The <code>fido_cred_set_authdata</code>(), <code>fido_cred_set_attstmt</code>(), <code>fido_cred_set_attobj</code>(), <code>fido_cred_set_x509</code>(), <code>fido_cred_set_sig</code>(), <code>fido_cred_set_id</code>(), and <code>fido_cred_set_clientdata_hash</code>() functions set the authenticator data, attestation statement, attestation object, attestation certificate, attestation signature, id, and client data hash parts of <var>cred</var> to <var>ptr</var>, where <var>ptr</var> points to <var>len</var> bytes. A copy of <var>ptr</var> is made, and no references to the passed pointer are kept.</p>
<p>The authenticator data passed to <code>fido_cred_set_authdata</code>() must be a CBOR-encoded byte string, as obtained from <code>fido_cred_authdata_ptr</code>(). Alternatively, a raw binary blob may be passed to <code>fido_cred_set_authdata_raw</code>(). An application calling <code>fido_cred_set_authdata</code>() does not need to call <code>fido_cred_set_id</code>(). The latter is meant to be used in contexts where the credential's authenticator data is not available.</p>
<p>The attestation statement passed to <code>fido_cred_set_attstmt</code>() must be a CBOR-encoded map, as obtained from <code>fido_cred_attstmt_ptr</code>(). An application calling <code>fido_cred_set_attstmt</code>() does not need to call <code>fido_cred_set_x509</code>() or <code>fido_cred_set_sig</code>(). The latter two are meant to be used in contexts where the credential's complete attestation statement is not available or required.</p>
<p>The attestation object passed to <code>fido_cred_set_attobj</code>() must be a CBOR-encoded map containing “authData”, “fmt”, and “attStmt”. An application calling <code>fido_cred_set_attobj</code>() does not need to call <code>fido_cred_set_fmt</code>(), <code>fido_cred_set_attstmt</code>(), <code>fido_cred_set_authdata</code>(), or <code>fido_cred_set_authdata_raw</code>(). <code>fido_cred_set_attobj</code>() may be useful in applications interfacing with the WebAuthn API, removing the need to first parse the attestation object to verify the credential.</p>
<p>The <code>fido_cred_set_clientdata</code>() function allows an application to set the client data hash of <var>cred</var> by specifying the credential's unhashed client data. This is required by Windows Hello, which calculates the client data hash internally. For compatibility with Windows Hello, applications should use <code>fido_cred_set_clientdata</code>() instead of <code>fido_cred_set_clientdata_hash</code>().</p>
<p>The <code>fido_cred_set_rp</code>() function sets the relying party <var>id</var> and <var>name</var> parameters of <var>cred</var>, where <var>id</var> and <var>name</var> are NUL-terminated UTF-8 strings. The contents of <var>id</var> and <var>name</var> are copied, and no references to the passed pointers are kept.</p>
<p>The <code>fido_cred_set_user</code>() function sets the user attributes of <var>cred</var>, where <var>user_id</var> points to <var>user_id_len</var> bytes and <var>name</var>, <var>display_name</var>, and <var>icon</var> are NUL-terminated UTF-8 strings. The contents of <var>user_id</var>, <var>name</var>, <var>display_name</var>, and <var>icon</var> are copied, and no references to the passed pointers are kept. Previously set user attributes are flushed. The <var>user_id</var>, <var>name</var>, <var>display_name</var>, and <var>icon</var> parameters may be NULL.</p>
<p>The <code>fido_cred_set_entattest</code>() function sets the enterprise attestation mode of <var>cred</var> to <var>ea</var>. At the moment, only the <code>FIDO_ENTATTEST_VENDOR</code> and <code>FIDO_ENTATTEST_PLATFORM</code> modes are supported. By default, or if <var>ea</var> is zero, no enterprise attestation is requested.</p>
<p>The <code>fido_cred_set_extensions</code>() function sets the extensions of <var>cred</var> to the bitmask <var>flags</var>. At the moment, only the <code>FIDO_EXT_CRED_BLOB</code>, <code>FIDO_EXT_CRED_PROTECT</code>, <code>FIDO_EXT_HMAC_SECRET</code>, <code>FIDO_EXT_HMAC_SECRET_MC</code>, <code>FIDO_EXT_MINPINLEN</code>, <code>FIDO_EXT_LARGEBLOB_KEY</code>, and <code>FIDO_EXT_PAYMENT</code> extensions are supported. If <var>flags</var> is zero, the extensions of <var>cred</var> are cleared.</p>
<p>The <code>fido_cred_set_blob</code>() function sets the “credBlob” to be stored with <var>cred</var> to the data pointed to by <var>ptr</var>, which must be <var>len</var> bytes long.</p>
<p>The <code>fido_cred_set_hmac_salt</code>() and <code>fido_cred_set_hmac_secret</code>() functions set the hmac-salt and hmac-secret parts of <var>cred</var> to <var>ptr</var>, where <var>ptr</var> points to <var>len</var> bytes. A copy of <var>ptr</var> is made and no references to the passed pointer are kept. The HMAC secret MakeCredential (hmac-secret-mc) extension is a CTAP 2.2 extension. Note that the resulting hmac-secret varies according to whether user verification was performed by the authenticator. The <code>fido_cred_set_hmac_secret</code>() function is normally only useful when writing tests.</p>
<p>The <code>fido_cred_set_pin_minlen</code>() function enables the CTAP 2.1 <code>FIDO_EXT_MINPINLEN</code> extension on <var>cred</var> and sets the expected minimum PIN length of <var>cred</var> to <var>len</var>, where <var>len</var> is greater than zero. If <var>len</var> is zero, the <code>FIDO_EXT_MINPINLEN</code> extension is disabled on <var>cred</var>.</p>
<p>The <code>fido_cred_set_prot</code>() function enables the CTAP 2.1 <code>FIDO_EXT_CRED_PROTECT</code> extension on <var>cred</var> and sets the protection of <var>cred</var> to the scalar <var>prot</var>. At the moment, only the <code>FIDO_CRED_PROT_UV_OPTIONAL</code>, <code>FIDO_CRED_PROT_UV_OPTIONAL_WITH_ID</code>, and <code>FIDO_CRED_PROT_UV_REQUIRED</code> protections are supported. If <var>prot</var> is zero, the protection of <var>cred</var> is cleared.</p>
<p>The <code>fido_cred_set_rk</code>() and <code>fido_cred_set_uv</code>() functions set the <i>rk</i> (resident/discoverable key) and <i>uv</i> (user verification) attributes of <var>cred</var>. Both are <code>FIDO_OPT_OMIT</code> by default, allowing the authenticator to use its default settings.</p>
<p>The <code>fido_cred_set_fmt</code>() function sets the attestation statement format identifier of <var>cred</var> to <var>fmt</var>, where <var>fmt</var> must be <var>packed</var> (the format used in FIDO2), <var>fido-u2f</var> (the format used in U2F), <var>tpm</var> (the format used by TPM-based authenticators), or <var>none</var>. A copy of <var>fmt</var> is made, and no references to the passed pointer are kept. Note that not all authenticators support FIDO2 and therefore may only be able to generate <var>fido-u2f</var> attestation statements.</p>
<p>The <code>fido_cred_set_type</code>() function sets the type of <var>cred to</var> <var>cose_alg</var>, where <var>cose_alg</var> is <code>COSE_ES256</code>, <code>COSE_ES384</code>, <code>COSE_RS256</code>, or <code>COSE_EDDSA</code>. The type of a credential may only be set once. Note that not all authenticators support COSE_RS256, COSE_ES384, or COSE_EDDSA.</p>
<p>Use of the <code>fido_cred_set_authdata</code> set of functions may happen in two distinct situations: when generating a new credential on a FIDO2 device, prior to fido_dev_make_cred(3) (i.e, in the context of a FIDO2 client), or when validating a generated credential using fido_cred_verify(3) (i.e, in the context of a FIDO2 server).</p>
<p>For a complete description of the generation of a FIDO2 credential and its verification, please refer to the FIDO2 specification. A concrete utilisation example of the <code>fido_cred_set_authdata</code> set of functions can be found in the cred.c example shipped with <i>libfido2</i>.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by the <code>fido_cred_set_authdata</code> set of functions are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_cred_exclude(3), fido_cred_verify(3), fido_dev_make_cred(3)</p>
