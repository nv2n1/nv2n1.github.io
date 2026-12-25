---

title: "libssh2_scp_send(3)"
name: "libssh2_scp_send"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_scp_send/"
description: "libssh2_scp_send – convenience macro for libssh2_scp_send_ex(3) calls"
---

<p>libssh2_scp_send – convenience macro for <i><a href="/docs/linux/man/3-libssh2_scp_send_ex/">libssh2_scp_send_ex</a>(3)</i> calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
LIBSSH2_CHANNEL *
libssh2_scp_send(LIBSSH2_SESSION *session, const char *path,
                 int mode, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>This is a macro defined in a public libssh2 header file that is using the underlying function <i><a href="/docs/linux/man/3-libssh2_scp_send_ex/">libssh2_scp_send_ex</a>(3)</i>.</p> <h2>RETURN VALUE</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_scp_send_ex/">libssh2_scp_send_ex</a>(3)</i></p> <h2>ERRORS</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_scp_send_ex/">libssh2_scp_send_ex</a>(3)</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_scp_send_ex/">libssh2_scp_send_ex</a>(3)</b></p>
