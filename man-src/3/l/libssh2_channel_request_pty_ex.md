---

title: "libssh2_channel_request_pty_ex(3)"
name: "libssh2_channel_request_pty_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_request_pty_ex/"
description: "libssh2_channel_request_pty_ex – short function description"
---

<p>libssh2_channel_request_pty_ex – short function description</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_request_pty_ex(LIBSSH2_CHANNEL *channel, const char *term,
                               unsigned int term_len,
                               const char *modes, unsigned int modes_len,
                               int width, int height,
                               int width_px, int height_px);
int
libssh2_channel_request_pty(LIBSSH2_CHANNEL *channel, const char *term);</code></pre><h2>DESCRIPTION</h2>
<p><i>channel</i> - Previously opened channel instance such as returned by <b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
<p><i>term</i> - Terminal emulation (e.g. vt102, ansi, etc...)</p>
<p><i>term_len</i> - Length of term parameter</p>
<p><i>modes</i> - Terminal mode modifier values</p>
<p><i>modes_len</i> - Length of modes parameter.</p>
<p><i>width</i> - Width of pty in characters</p>
<p><i>height</i> - Height of pty in characters</p>
<p><i>width_px</i> - Width of pty in pixels</p>
<p><i>height_px</i> - Height of pty in pixels</p>
<p>Request a PTY on an established channel. Note that this does not make sense for all channel types and may be ignored by the server despite returning success.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_CHANNEL_REQUEST_DENIED</i> -</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
