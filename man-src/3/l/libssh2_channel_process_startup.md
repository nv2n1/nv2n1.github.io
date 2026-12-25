---

title: "libssh2_channel_process_startup(3)"
name: "libssh2_channel_process_startup"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_process_startup/"
description: "libssh2_channel_process_startup – request a shell on a channel"
---

<p>libssh2_channel_process_startup – request a shell on a channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_process_startup(LIBSSH2_CHANNEL *channel,
                                const char *request,
                                unsigned int request_len,
                                const char *message,
                                unsigned int message_len);</code></pre><h2>DESCRIPTION</h2>
<p><i>channel</i> - Active session channel instance.</p>
<p><i>request</i> - Type of process to startup. The SSH2 protocol currently defines shell, exec, and subsystem as standard process services.</p>
<p><i>request_len</i> - Length of request parameter.</p>
<p><i>message</i> - Request specific message data to include.</p>
<p><i>message_len</i> - Length of message parameter.</p>
<p>Initiate a request on a session type channel such as returned by <b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_CHANNEL_REQUEST_DENIED</i> -</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
