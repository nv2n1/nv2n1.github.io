---

title: "libssh2_channel_x11_req_ex(3)"
name: "libssh2_channel_x11_req_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_x11_req_ex/"
description: "libssh2_channel_x11_req_ex – request an X11 forwarding channel"
---

<p>libssh2_channel_x11_req_ex – request an X11 forwarding channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_x11_req_ex(LIBSSH2_CHANNEL *channel, int single_connection,
                           const char *auth_proto, const char *auth_cookie,
                           int screen_number);
int
libssh2_channel_x11_req(LIBSSH2_CHANNEL *channel,
                        int screen_number);</code></pre><h2>DESCRIPTION</h2>
<p><i>channel</i> - Previously opened channel instance such as returned by <b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
<p><i>single_connection</i> - non-zero to only forward a single connection.</p>
<p><i>auth_proto</i> - X11 authentication protocol to use</p>
<p><i>auth_cookie</i> - the cookie (hexadecimal encoded).</p>
<p><i>screen_number</i> - the XLL screen to forward</p>
<p>Request an X11 forwarding on <i>channel</i>. To use X11 forwarding, <b>libssh2_session_callback_set2(3)</b> must first be called to set <b>LIBSSH2_CALLBACK_X11</b>. This callback will be invoked when the remote host accepts the X11 forwarding.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_CHANNEL_REQUEST_DENIED</i> -</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b> <b>libssh2_session_callback_set2(3)</b></p>
