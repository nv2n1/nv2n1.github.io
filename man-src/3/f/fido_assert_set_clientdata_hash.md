---
title: "fido_assert_set_clientdata_hash(3)"
name: "fido_assert_set_clientdata_hash"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_assert_set_clientdata_hash/"
description: "fido_assert_set_clientdata_hash – set parameters of a FIDO2 assertion"
---

<p><code>fido_assert_set_authdata</code>, <code>fido_assert_set_authdata_raw</code>, <code>fido_assert_set_clientdata</code>, <code>fido_assert_set_clientdata_hash</code>, <code>fido_assert_set_count</code>, <code>fido_assert_set_extensions</code>, <code>fido_assert_set_hmac_salt</code>, <code>fido_assert_set_hmac_secret</code>, <code>fido_assert_set_up</code>, <code>fido_assert_set_uv</code>, <code>fido_assert_set_rp</code>, <code>fido_assert_set_sig</code>, <code>fido_assert_set_winhello_appid</code> – set parameters of a FIDO2 assertion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
typedef enum {
	FIDO_OPT_OMIT = 0, /* use authenticator's default */
	FIDO_OPT_FALSE,    /* explicitly set option to false */
        FIDO_OPT_TRUE,     /* explicitly set option to true */
} fido_opt_t;
int
fido_assert_set_authdata(fido_assert_t *assert, size_t idx, const unsigned char *ptr, size_t len);
int
fido_assert_set_authdata_raw(fido_assert_t *assert, size_t idx, const unsigned char *ptr, size_t len);
int
fido_assert_set_clientdata(fido_assert_t *assert, const unsigned char *ptr, size_t len);
int
fido_assert_set_clientdata_hash(fido_assert_t *assert, const unsigned char *ptr, size_t len);
int
fido_assert_set_count(fido_assert_t *assert, size_t n);
int
fido_assert_set_extensions(fido_assert_t *assert, int flags);
int
fido_assert_set_hmac_salt(fido_assert_t *assert, const unsigned char *ptr, size_t len);
int
fido_assert_set_hmac_secret(fido_assert_t *assert, size_t idx, const unsigned char *ptr, size_t len);
int
fido_assert_set_up(fido_assert_t *assert, fido_opt_t up);
int
fido_assert_set_uv(fido_assert_t *assert, fido_opt_t uv);
int
fido_assert_set_rp(fido_assert_t *assert, const char *id);
int
fido_assert_set_sig(fido_assert_t *assert, size_t idx, const unsigned char *ptr, size_t len);
int
fido_assert_set_winhello_appid(fido_assert_t *assert, const char *id);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_assert_set_authdata</code> set of functions define the various parameters of a FIDO2 assertion, allowing a <var>fido_assert_t</var> type to be prepared for a subsequent call to fido_dev_get_assert(3) or fido_assert_verify(3). For the complete specification of a FIDO2 assertion and the format of its constituent parts, please refer to the Web Authentication (webauthn) standard.</p>
<p>The <code>fido_assert_set_count</code>() function sets the number of assertion statements in <var>assert</var> to <var>n</var>.</p>
<p>The <code>fido_assert_set_authdata</code>() and <code>fido_assert_set_sig</code>() functions set the authenticator data and signature parts of the statement with index <var>idx</var> of <var>assert</var> to <var>ptr</var>, where <var>ptr</var> points to <var>len</var> bytes. A copy of <var>ptr</var> is made, and no references to the passed pointer are kept. Please note that the first assertion statement of <var>assert</var> has an <var>idx</var> of <i>0</i>. The authenticator data passed to <code>fido_assert_set_authdata</code>() must be a CBOR-encoded byte string, as obtained from <code>fido_assert_authdata_ptr</code>(). Alternatively, a raw binary blob may be passed to <code>fido_assert_set_authdata_raw</code>().</p>
<p>The <code>fido_assert_set_clientdata_hash</code>() function sets the client data hash of <var>assert</var> to <var>ptr</var>, where <var>ptr</var> points to <var>len</var> bytes. A copy of <var>ptr</var> is made, and no references to the passed pointer are kept.</p>
<p>The <code>fido_assert_set_clientdata</code>() function allows an application to set the client data hash of <var>assert</var> by specifying the assertion's unhashed client data. This is required by Windows Hello, which calculates the client data hash internally. For compatibility with Windows Hello, applications should use <code>fido_assert_set_clientdata</code>() instead of <code>fido_assert_set_clientdata_hash</code>().</p>
<p>The <code>fido_assert_set_rp</code>() function sets the relying party <var>id</var> of <var>assert</var>, where <var>id</var> is a NUL-terminated UTF-8 string. The content of <var>id</var> is copied, and no references to the passed pointer are kept.</p>
<p>The <code>fido_assert_set_extensions</code>() function sets the extensions of <var>assert</var> to the bitmask <var>flags</var>. At the moment, only the <code>FIDO_EXT_CRED_BLOB</code>, <code>FIDO_EXT_HMAC_SECRET</code>, <code>FIDO_EXT_LARGEBLOB_KEY</code>, and <code>FIDO_EXT_PAYMENT</code> extensions are supported. If <var>flags</var> is zero, the extensions of <var>assert</var> are cleared. Enabling <code>FIDO_EXT_PAYMENT</code> does not affect how fido_assert_verify(3) verifies the RP ID; the platform is responsible for determining what constitutes a payment authentication.</p>
<p>The <code>fido_assert_set_hmac_salt</code>() and <code>fido_assert_set_hmac_secret</code>() functions set the hmac-salt and hmac-secret parts of <var>assert</var> to <var>ptr</var>, where <var>ptr</var> points to <var>len</var> bytes. A copy of <var>ptr</var> is made, and no references to the passed pointer are kept. The HMAC Secret (hmac-secret) Extension is a CTAP 2.0 extension. Note that the resulting hmac-secret varies according to whether user verification was performed by the authenticator. The <code>fido_assert_set_hmac_secret</code>() function is normally only useful when writing tests.</p>
<p>The <code>fido_assert_set_up</code>() and <code>fido_assert_set_uv</code>() functions set the <var>up</var> (user presence) and <var>uv</var> (user verification) attributes of <var>assert</var>. Both are <code>FIDO_OPT_OMIT</code> by default, allowing the authenticator to use its default settings.</p>
<p>The <code>fido_assert_set_winhello_appid</code>() function sets the U2F application <var>id</var> (“U2F AppID”) of <var>assert</var>, where <var>id</var> is a NUL-terminated UTF-8 string. The content of <var>id</var> is copied, and no references to the passed pointer are kept. The <code>fido_assert_set_winhello_appid</code>() function is a no-op unless <var>assert</var> is passed to fido_dev_get_assert(3) with a device <var>dev</var> on which fido_dev_is_winhello(3) holds true. In this case, <i>libfido2</i> will instruct Windows Hello to try the assertion twice, first with the <var>id</var> passed to <code>fido_assert_set_rp</code>(), and a second time with the <var>id</var> passed to <code>fido_assert_set_winhello_appid</code>(). If the second assertion succeeds, fido_assert_rp_id(3) will point to the U2F AppID once fido_dev_get_assert(3) completes. This mechanism exists in Windows Hello to ensure U2F backwards compatibility without the application inadvertently prompting the user twice. Note that <code>fido_assert_set_winhello_appid</code>() is not needed on platforms offering CTAP primitives, since the authenticator can be silently probed for the existence of U2F credentials.</p>
<p>Use of the <code>fido_assert_set_authdata</code> set of functions may happen in two distinct situations: when asking a FIDO2 device to produce a series of assertion statements, prior to fido_dev_get_assert(3) (i.e, in the context of a FIDO2 client), or when verifying assertion statements using fido_assert_verify(3) (i.e, in the context of a FIDO2 server).</p>
<p>For a complete description of the generation of a FIDO2 assertion and its verification, please refer to the FIDO2 specification. An example of how to use the <code>fido_assert_set_authdata</code> set of functions can be found in the examples/assert.c file shipped with <i>libfido2</i>.</p> <h2>RETURN VALUES</h2>
<p>The <code>fido_assert_set_authdata</code> functions return <code>FIDO_OK</code> on success. The error codes returned by the <code>fido_assert_set_authdata</code> set of functions are defined in <code>&lt;fido/err.h&gt;</code>.</p> <h2>SEE ALSO</h2>
<p>fido_assert_allow_cred(3), fido_assert_verify(3), fido_dev_get_assert(3), fido_dev_is_winhello(3)</p>
