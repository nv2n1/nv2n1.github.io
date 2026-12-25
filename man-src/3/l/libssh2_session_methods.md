---

title: "libssh2_session_methods(3)"
name: "libssh2_session_methods"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_methods/"
description: "libssh2_session_methods – return the currently active algorithms"
---

<p>libssh2_session_methods – return the currently active algorithms</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
const char *
libssh2_session_methods(LIBSSH2_SESSION *session, int method_type);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>method_type</i> - one of the method type constants: LIBSSH2_METHOD_KEX, LIBSSH2_METHOD_HOSTKEY, LIBSSH2_METHOD_CRYPT_CS, LIBSSH2_METHOD_CRYPT_SC, LIBSSH2_METHOD_MAC_CS, LIBSSH2_METHOD_MAC_SC, LIBSSH2_METHOD_COMP_CS, LIBSSH2_METHOD_COMP_SC, LIBSSH2_METHOD_LANG_CS, LIBSSH2_METHOD_LANG_SC, LIBSSH2_METHOD_SIGN_ALGO.</p>
<p>Returns the actual method negotiated for a particular transport parameter.</p> <h2>RETURN VALUE</h2>
<p>Negotiated method or NULL if the session has not yet been started.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_INVAL</i> - The requested method type was invalid.</p>
<p><i>LIBSSH2_ERROR_METHOD_NONE</i> - no method has been set</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
