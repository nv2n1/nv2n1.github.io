---

title: "libssh2_session_get_blocking(3)"
name: "libssh2_session_get_blocking"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_get_blocking/"
description: "libssh2_session_get_blocking – evaluate blocking mode on session"
---

<p>libssh2_session_get_blocking – evaluate blocking mode on session</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_get_blocking(LIBSSH2_SESSION *session);</code></pre><h2>DESCRIPTION</h2>
<p>Returns 0 if the state of the session has previously be set to non-blocking and it returns 1 if the state was set to blocking.</p> <h2>RETURN VALUE</h2>
<p>See description.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_set_blocking/">libssh2_session_set_blocking</a>(3)</b></p>
