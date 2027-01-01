---
title: "fido_dev_supports_permissions(3)"
name: "fido_dev_supports_permissions"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_supports_permissions/"
description: "fido_dev_supports_permissions – FIDO2 device open/close and related functions"
---

<p><code>fido_dev_open</code>, <code>fido_dev_open_with_info</code>, <code>fido_dev_close</code>, <code>fido_dev_cancel</code>, <code>fido_dev_new</code>, <code>fido_dev_new_with_info</code>, <code>fido_dev_free</code>, <code>fido_dev_force_fido2</code>, <code>fido_dev_force_u2f</code>, <code>fido_dev_is_fido2</code>, <code>fido_dev_is_winhello</code>, <code>fido_dev_supports_credman</code>, <code>fido_dev_supports_cred_prot</code>, <code>fido_dev_supports_permissions</code>, <code>fido_dev_supports_pin</code>, <code>fido_dev_supports_uv</code>, <code>fido_dev_has_pin</code>, <code>fido_dev_has_uv</code>, <code>fido_dev_protocol</code>, <code>fido_dev_build</code>, <code>fido_dev_flags</code>, <code>fido_dev_major</code>, <code>fido_dev_minor</code> – FIDO2 device open/close and related functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_open(fido_dev_t *dev, const char *path);
int
fido_dev_open_with_info(fido_dev_t *dev);
int
fido_dev_close(fido_dev_t *dev);
int
fido_dev_cancel(fido_dev_t *dev);
fido_dev_t *
fido_dev_new(void);
fido_dev_t *
fido_dev_new_with_info(const fido_dev_info_t *);
void
fido_dev_free(fido_dev_t **dev_p);
void
fido_dev_force_fido2(fido_dev_t *dev);
void
fido_dev_force_u2f(fido_dev_t *dev);
bool
fido_dev_is_fido2(const fido_dev_t *dev);
bool
fido_dev_is_winhello(const fido_dev_t *dev);
bool
fido_dev_supports_credman(const fido_dev_t *dev);
bool
fido_dev_supports_cred_prot(const fido_dev_t *dev);
bool
fido_dev_supports_permissions(const fido_dev_t *dev);
bool
fido_dev_supports_pin(const fido_dev_t *dev);
bool
fido_dev_supports_uv(const fido_dev_t *dev);
bool
fido_dev_has_pin(const fido_dev_t *dev);
bool
fido_dev_has_uv(const fido_dev_t *dev);
uint8_t
fido_dev_protocol(const fido_dev_t *dev);
uint8_t
fido_dev_build(const fido_dev_t *dev);
uint8_t
fido_dev_flags(const fido_dev_t *dev);
uint8_t
fido_dev_major(const fido_dev_t *dev);
uint8_t
fido_dev_minor(const fido_dev_t *dev);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_dev_open</code>() function opens the device pointed to by <var>path</var>, where <var>dev</var> is a freshly allocated or otherwise closed <var>fido_dev_t</var>. If <var>dev</var> claims to be FIDO2, <i>libfido2</i> will attempt to speak FIDO2 to <var>dev</var>. If that fails, <i>libfido2</i> will fallback to U2F unless the <code>FIDO_DISABLE_U2F_FALLBACK</code> flag was set in fido_init(3).</p>
<p>The <code>fido_dev_open_with_info</code>() function opens <var>dev</var> as previously allocated using <code>fido_dev_new_with_info</code>().</p>
<p>The <code>fido_dev_close</code>() function closes the device represented by <var>dev</var>. If <var>dev</var> is already closed, <code>fido_dev_close</code>() is a NOP.</p>
<p>The <code>fido_dev_cancel</code>() function cancels any pending requests on <var>dev</var>.</p>
<p>The <code>fido_dev_new</code>() function returns a pointer to a newly allocated, empty <var>fido_dev_t</var>. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_dev_new_with_info</code>() function returns a pointer to a newly allocated <var>fido_dev_t</var> with <var>fido_dev_info_t</var> parameters, for use with fido_dev_info_manifest(3) and <code>fido_dev_open_with_info</code>(). If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_dev_free</code>() function releases the memory backing <var>*dev_p</var>, where <var>*dev_p</var> must have been previously allocated by <code>fido_dev_new</code>(). On return, <var>*dev_p</var> is set to NULL. Either <var>dev_p</var> or <var>*dev_p</var> may be NULL, in which case <code>fido_dev_free</code>() is a NOP.</p>
<p>The <code>fido_dev_force_fido2</code>() function can be used to force CTAP2 communication with <var>dev</var>, where <var>dev</var> is an open device.</p>
<p>The <code>fido_dev_force_u2f</code>() function can be used to force CTAP1 (U2F) communication with <var>dev</var>, where <var>dev</var> is an open device.</p>
<p>The <code>fido_dev_is_fido2</code>() function returns <code>true</code> if <var>dev</var> is a FIDO2 device.</p>
<p>The <code>fido_dev_is_winhello</code>() function returns <code>true</code> if <var>dev</var> is a Windows Hello device.</p>
<p>The <code>fido_dev_supports_credman</code>() function returns <code>true</code> if <var>dev</var> supports CTAP 2.1 Credential Management.</p>
<p>The <code>fido_dev_supports_cred_prot</code>() function returns <code>true</code> if <var>dev</var> supports CTAP 2.1 Credential Protection.</p>
<p>The <code>fido_dev_supports_permissions</code>() function returns <code>true</code> if <var>dev</var> supports CTAP 2.1 UV token permissions.</p>
<p>The <code>fido_dev_supports_pin</code>() function returns <code>true</code> if <var>dev</var> supports CTAP 2.0 Client PINs.</p>
<p>The <code>fido_dev_supports_uv</code>() function returns <code>true</code> if <var>dev</var> supports a built-in user verification method.</p>
<p>The <code>fido_dev_has_pin</code>() function returns <code>true</code> if <var>dev</var> has a CTAP 2.0 Client PIN set.</p>
<p>The <code>fido_dev_has_uv</code>() function returns <code>true</code> if <var>dev</var> supports built-in user verification and its user verification feature is configured.</p>
<p>The <code>fido_dev_protocol</code>() function returns the CTAPHID protocol version identifier of <var>dev</var>.</p>
<p>The <code>fido_dev_build</code>() function returns the CTAPHID build version number of <var>dev</var>.</p>
<p>The <code>fido_dev_flags</code>() function returns the CTAPHID capabilities flags of <var>dev</var>.</p>
<p>The <code>fido_dev_major</code>() function returns the CTAPHID major version number of <var>dev</var>.</p>
<p>The <code>fido_dev_minor</code>() function returns the CTAPHID minor version number of <var>dev</var>.</p>
<p>For the format and meaning of the CTAPHID parameters returned by functions above, please refer to the FIDO Client to Authenticator Protocol (CTAP) specification.</p> <h2>RETURN VALUES</h2>
<p>On success, <code>fido_dev_open</code>(), <code>fido_dev_open_with_info</code>(), and <code>fido_dev_close</code>() return <code>FIDO_OK</code>. On error, a different error code defined in <code>&lt;fido/err.h&gt;</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_dev_info_manifest(3), fido_dev_set_io_functions(3), fido_init(3)</p>
