---

title: "libssh2_hostkey_hash(3)"
name: "libssh2_hostkey_hash"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_hostkey_hash/"
description: "libssh2_hostkey_hash – return a hash of the remote host's key"
---

<p>libssh2_hostkey_hash – return a hash of the remote host's key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
const char *
libssh2_hostkey_hash(LIBSSH2_SESSION *session, int hash_type);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>hash_type</i> - One of: <b>LIBSSH2_HOSTKEY_HASH_MD5</b>, <b>LIBSSH2_HOSTKEY_HASH_SHA1</b> or <b>LIBSSH2_HOSTKEY_HASH_SHA256</b>.</p>
<p>Returns the computed digest of the remote system's hostkey. The length of the returned string is hash_type specific (e.g. 16 bytes for MD5, 20 bytes for SHA1, 32 bytes for SHA256).</p> <h2>RETURN VALUE</h2>
<p>Computed hostkey hash value, or NULL if the information is not available (either the session has not yet been started up, or the requested hash algorithm was not available). The hash consists of raw binary bytes, not hex digits, so it is not directly printable.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
