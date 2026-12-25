---

title: "libssh2_session_free(3)"
name: "libssh2_session_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_free/"
description: "libssh2_session_free – frees resources associated with a session instance"
---

<p>libssh2_session_free – frees resources associated with a session instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_free(LIBSSH2_SESSION *session);</code></pre><h2>DESCRIPTION</h2>
<p>Frees all resources associated with a session instance. Typically called after <b><a href="/docs/linux/man/3-libssh2_session_disconnect_ex/">libssh2_session_disconnect_ex</a>(3)</b></p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_session_disconnect_ex/">libssh2_session_disconnect_ex</a>(3)</b></p>
