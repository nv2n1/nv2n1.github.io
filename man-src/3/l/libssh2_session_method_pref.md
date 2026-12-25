---

title: "libssh2_session_method_pref(3)"
name: "libssh2_session_method_pref"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_method_pref/"
description: "libssh2_session_method_pref – set preferred key exchange method"
---

<p>libssh2_session_method_pref – set preferred key exchange method</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_method_pref(LIBSSH2_SESSION *session,
                            int method_type, const char *prefs);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>method_type</i> - One of the Method Type constants.</p>
<p><i>prefs</i> - Coma delimited list of preferred methods to use with the most preferred listed first and the least preferred listed last. If a method is listed which is not supported by libssh2 it will be ignored and not sent to the remote host during protocol negotiation.</p>
<p>Set preferred methods to be negotiated. These preferences must be set prior to calling <b>libssh2_session_handshake(3)</b> as they are used during the protocol initiation phase.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_INVAL</i> - The requested method type was invalid.</p>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_METHOD_NOT_SUPPORTED</i> - The requested method is not supported.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b> <b>libssh2_session_handshake(3)</b></p>
