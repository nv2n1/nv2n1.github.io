---

title: "libssh2_session_banner_set(3)"
name: "libssh2_session_banner_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_banner_set/"
description: "libssh2_session_banner_set – set the SSH protocol banner for the local client"
---

<p>libssh2_session_banner_set – set the SSH protocol banner for the local client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_banner_set(LIBSSH2_SESSION *session, const char *banner);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>banner</i> - A pointer to a zero-terminated string holding the user defined banner</p>
<p>Set the banner that will be sent to the remote host when the SSH session is started with <i>libssh2_session_handshake(3)</i> This is optional; a banner corresponding to the protocol and libssh2 version will be sent by default.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p> <h2>AVAILABILITY</h2>
<p>Added in 1.4.0.</p>
<p>Before 1.4.0 this function was known as <a href="/docs/linux/man/3-libssh2_banner_set/">libssh2_banner_set</a>(3)</p> <h2>SEE ALSO</h2>
<p><b>libssh2_session_handshake(3),</b> <b><a href="/docs/linux/man/3-libssh2_session_banner_get/">libssh2_session_banner_get</a>(3)</b></p>
