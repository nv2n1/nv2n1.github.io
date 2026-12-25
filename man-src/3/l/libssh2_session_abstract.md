---

title: "libssh2_session_abstract(3)"
name: "libssh2_session_abstract"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_abstract/"
description: "libssh2_session_abstract – return a pointer to a session's abstract pointer"
---

<p>libssh2_session_abstract – return a pointer to a session's abstract pointer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
void **
libssh2_session_abstract(LIBSSH2_SESSION *session);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p>Return a pointer to where the abstract pointer provided to <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b> is stored. By providing a doubly de-referenced pointer, the internal storage of the session instance may be modified in place.</p> <h2>RETURN VALUE</h2>
<p>A pointer to session internal storage whose contents point to previously provided abstract data.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
