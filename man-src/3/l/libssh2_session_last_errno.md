---

title: "libssh2_session_last_errno(3)"
name: "libssh2_session_last_errno"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_last_errno/"
description: "libssh2_session_last_errno – get the most recent error number"
---

<p>libssh2_session_last_errno – get the most recent error number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_last_errno(LIBSSH2_SESSION *session);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p>Determine the most recent error condition.</p> <h2>RETURN VALUE</h2>
<p>Numeric error code corresponding to the the Error Code constants.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_last_error/">libssh2_session_last_error</a>(3)</b> <b>libssh2_session_set_last_error(3)</b></p>
