---
title: "fido_dev_puat_len(3)"
name: "fido_dev_puat_len"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_puat_len/"
description: "fido_dev_get_puat, fido_dev_set_puat, fido_dev_puat_ptr, fido_dev_puat_len – FIDO2 PIN/UV Auth token management functions"
---

<p><code>fido_dev_get_puat</code>, <code>fido_dev_set_puat</code>, <code>fido_dev_puat_ptr</code>, <code>fido_dev_puat_len</code> – FIDO2 PIN/UV Auth token management functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_get_puat(fido_dev_t *dev, unsigned int perm, const char *rpid, const char *pin);
int
fido_dev_set_puat(fido_dev_t *dev, const unsigned char *ptr, size_t len);
const unsigned char *
fido_dev_puat_ptr(const fido_dev_t *dev);
size_t
fido_dev_puat_len(const fido_dev_t *dev);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_dev_get_puat</code>() negotiates a FIDO2 PIN/UV Auth token with the permission bitmask specified by <var>perm</var> and associates it with <var>dev</var>. If <var>perm</var> does not require specifying a relying party ID, <var>rpid</var> may be NULL. Otherwise <var>rpid</var> must point to a NUL-terminated UTF-8 string. If a PIN is not needed to authenticate against <var>dev</var>, then <var>pin</var> may be NULL. Otherwise <var>pin</var> must point to a NUL-terminated UTF-8 string. Supported flags for <var>perm</var> are</p>
<dl> 
<dt><code>FIDO_PUAT_MAKECRED</code></dt> 
<dd>Permission for <code>fido_dev_make_cred</code>(). An <var>rpid</var> is required.</dd> 
<dt><code>FIDO_PUAT_GETASSERT</code></dt> 
<dd>Permission for <code>fido_dev_get_assert</code>(). An <var>rpid</var> is required.</dd> 
<dt><code>FIDO_PUAT_CREDMAN</code></dt> 
<dd>Permission for the credential management API. An <var>rpid</var> is optional.</dd> 
<dt><code>FIDO_PUAT_BIOENROLL</code></dt> 
<dd>Permission for the biometric enrollment API. The <var>rpid</var> is ignored.</dd> 
<dt><code>FIDO_PUAT_LARGEBLOB</code></dt> 
<dd>Permission for the large blobs API. The <var>rpid</var> is ignored.</dd> 
<dt><code>FIDO_PUAT_CONFIG</code></dt> 
<dd>Permission for the authenticator config API. The <var>rpid</var> is ignored.</dd> 
<dt><code>FIDO_PUAT_CREDMAN_RO</code></dt> 
<dd>Persistent read-only permission for the credential management API. The <var>rpid</var> is ignored.</dd>
</dl>
<p>The <code>fido_dev_set_puat</code>() function can be used to associate a token retrieved out-of-band with <var>dev</var>. No references to <var>ptr</var> are kept. If <var>ptr</var> is NULL or <var>len</var> is zero, the token is cleared from <var>dev</var>.</p>
<p>The <code>fido_dev_puat_ptr</code>() function returns a pointer to the PIN/UV Auth token currently associated with <var>dev</var>. The corresponding length can be obtained by calling <code>fido_dev_puat_len</code>().</p>
<p>Associating a token with <var>dev</var> has the main benefit of reducing the user interaction to a minimum in a sequence of operations where each would require some form of UV. Likewise, if multiple operations in a sequence need to be authenticated by a PIN, using a token avoids the need of caching the PIN for the duration of the whole sequence.</p>
<p>Once a token is associated with <var>dev</var>, it will take precedence over the regular PIN/UV Authentication for all operations that support the use of a token, until it is cleared from <var>dev</var>. The validity of the token is determined by the authenticator; it may expire and its permissions may be affected by its use. An invalid token is not automatically cleared from <var>dev</var>. Applications can call <code>fido_dev_set_puat</code>() or <code>fido_dev_get_puat</code>() to discard or obtain a new PIN/UV Auth token and retry the failed operation as appropriate.</p>
<p>For further details on token semantics, please refer to the FIDO Client to Authenticator Protocol (CTAP) standard.</p> <h2>RETURN VALUES</h2>
<p>On success, <code>fido_dev_get_puat</code>() and <code>fido_dev_set_puat</code>() return <code>FIDO_OK</code>. On error, a different error code defined in <code>&lt;fido/err.h&gt;</code> is returned.</p>
<p><code>fido_dev_puat_ptr</code>() may return NULL if there is no PIN/UV Auth token associated with <var>dev</var>. If not NULL, the returned pointer is guaranteed to exist until either <code>fido_dev_get_puat</code>() <code>fido_dev_set_puat</code>(), or <code>fido_dev_free</code>() is invoked.</p> <h2>SEE ALSO</h2>
<p>fido_dev_new(3)</p>
