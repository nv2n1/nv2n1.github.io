---

title: "libssh2_channel_read_stderr(3)"
name: "libssh2_channel_read_stderr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_read_stderr/"
description: "libssh2_channel_read_stderr – convenience macro for libssh2_channel_read_ex(3) calls"
---

<p>libssh2_channel_read_stderr – convenience macro for <i><a href="/docs/linux/man/3-libssh2_channel_read_ex/">libssh2_channel_read_ex</a>(3)</i> calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
ssize_t
libssh2_channel_read_stderr(LIBSSH2_CHANNEL *channel,
                            char *buf, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p>This is a macro defined in a public libssh2 header file that is using the underlying function <i><a href="/docs/linux/man/3-libssh2_channel_read_ex/">libssh2_channel_read_ex</a>(3)</i>.</p> <h2>RETURN VALUE</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_channel_read_ex/">libssh2_channel_read_ex</a>(3)</i></p> <h2>ERRORS</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_channel_read_ex/">libssh2_channel_read_ex</a>(3)</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_read_ex/">libssh2_channel_read_ex</a>(3)</b></p>
