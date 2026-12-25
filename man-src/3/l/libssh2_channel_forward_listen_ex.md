---

title: "libssh2_channel_forward_listen_ex(3)"
name: "libssh2_channel_forward_listen_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_forward_listen_ex/"
description: "libssh2_channel_forward_listen_ex – listen to inbound connections"
---

<p>libssh2_channel_forward_listen_ex – listen to inbound connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
LIBSSH2_LISTENER *
libssh2_channel_forward_listen_ex(LIBSSH2_SESSION *session,
                                  char *host, int port,
                                  int *bound_port, int queue_maxsize);
LIBSSH2_LISTENER *
libssh2_channel_forward_listen(LIBSSH2_SESSION *session, int port);</code></pre><h2>DESCRIPTION</h2>
<p>Instruct the remote SSH server to begin listening for inbound TCP/IP connections. New connections will be queued by the library until accepted by <i><a href="/docs/linux/man/3-libssh2_channel_forward_accept/">libssh2_channel_forward_accept</a>(3)</i>.</p>
<p><i>session</i> - instance as returned by libssh2_session_init().</p>
<p><i>host</i> - specific address to bind to on the remote host. Binding to 0.0.0.0 (default when NULL is passed) will bind to all available addresses.</p>
<p><i>port</i> - port to bind to on the remote host. When 0 is passed, the remote host will select the first available dynamic port.</p>
<p><i>bound_port</i> - Populated with the actual port bound on the remote host. Useful when requesting dynamic port numbers.</p>
<p><i>queue_maxsize</i> - Maximum number of pending connections to queue before rejecting further attempts.</p>
<p><i><a href="/docs/linux/man/3-libssh2_channel_forward_listen/">libssh2_channel_forward_listen</a>(3)</i> is a macro.</p> <h2>RETURN VALUE</h2>
<p>A newly allocated LIBSSH2_LISTENER instance or NULL on failure.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_PROTO</i> - An invalid SSH protocol response was received on the socket.</p>
<p><i>LIBSSH2_ERROR_REQUEST_DENIED</i> - The remote server refused the request.</p>
<p><i>LIBSSH2_ERROR_EAGAIN</i> - Marked for non-blocking I/O but the call would block.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_forward_accept/">libssh2_channel_forward_accept</a>(3)</b></p>
