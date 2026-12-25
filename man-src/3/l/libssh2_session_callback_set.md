---

title: "libssh2_session_callback_set(3)"
name: "libssh2_session_callback_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_callback_set/"
description: "libssh2_session_callback_set – set a callback function"
---

<p>libssh2_session_callback_set – set a callback function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
void *
libssh2_session_callback_set(LIBSSH2_SESSION *session,
                             int cbtype, void *callback);</code></pre><h2>DESCRIPTION</h2>
<p>This function is <b>DEPRECATED</b> in 1.11.1. Use the <i>libssh2_session_callback_set2(3)</i> function instead!</p>
<p>This implementation is expecting and returning a data pointer for callback functions.</p>
<p>For the details about the replacement function, see <b>libssh2_session_callback_set2(3)</b> which is expecting and returning a function pointer.</p>
 <h2>RETURN VALUE</h2>
<p>Pointer to previous callback handler. Returns NULL if no prior callback handler was set or the callback type was unknown.</p> <h2>SEE ALSO</h2>
<p><b>libssh2_session_callback_set2(3)</b> <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b> <b>libssh2_agent_sign(3)</b></p>
