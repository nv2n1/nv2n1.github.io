---

title: "libssh2_channel_send_eof(3)"
name: "libssh2_channel_send_eof"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_send_eof/"
description: "libssh2_channel_send_eof – send EOF to remote server"
---

<p>libssh2_channel_send_eof – send EOF to remote server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_send_eof(LIBSSH2_CHANNEL *channel);</code></pre><h2>DESCRIPTION</h2>
<p>Tell the remote host that no further data will be sent on the specified channel. Processes typically interpret this as a closed stdin descriptor.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_wait_eof/">libssh2_channel_wait_eof</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_channel_eof/">libssh2_channel_eof</a>(3)</b></p>
