---

title: "libssh2_channel_forward_cancel(3)"
name: "libssh2_channel_forward_cancel"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_forward_cancel/"
description: "libssh2_channel_forward_cancel – cancel a forwarded TCP port"
---

<p>libssh2_channel_forward_cancel – cancel a forwarded TCP port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_forward_cancel(LIBSSH2_LISTENER *listener);</code></pre><h2>DESCRIPTION</h2>
<p><i>listener</i> - Forwarding listener instance as returned by <b><a href="/docs/linux/man/3-libssh2_channel_forward_listen_ex/">libssh2_channel_forward_listen_ex</a>(3)</b></p>
<p>Instruct the remote host to stop listening for new connections on a previously requested host/port.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_forward_listen_ex/">libssh2_channel_forward_listen_ex</a>(3)</b></p>
