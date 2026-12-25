---

title: "libssh2_session_disconnect_ex(3)"
name: "libssh2_session_disconnect_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_disconnect_ex/"
description: "libssh2_session_disconnect_ex – terminate transport layer"
---

<p>libssh2_session_disconnect_ex – terminate transport layer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_disconnect_ex(LIBSSH2_SESSION *session, int reason,
                              const char *description,
                              const char *lang);
int
libssh2_session_disconnect(LIBSSH2_SESSION *session,
                           const char *description);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>reason</i> - One of the Disconnect Reason constants.</p>
<p><i>description</i> - Human readable reason for disconnection.</p>
<p><i>lang</i> - Localization string describing the language/encoding of the description provided.</p>
<p>Send a disconnect message to the remote host associated with <i>session</i>, along with a <i>reason</i> symbol and a verbose <i>description</i>.</p>
<p>As a convenience, the macro <b><a href="/docs/linux/man/3-libssh2_session_disconnect/">libssh2_session_disconnect</a>(3)</b> is provided. It calls <b><a href="/docs/linux/man/3-libssh2_session_disconnect_ex/">libssh2_session_disconnect_ex</a>(3)</b> with <i>reason</i> set to SSH_DISCONNECT_BY_APPLICATION and <i>lang</i> set to an empty string.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
