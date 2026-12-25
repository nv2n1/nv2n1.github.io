---

title: "libssh2_channel_setenv_ex(3)"
name: "libssh2_channel_setenv_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_setenv_ex/"
description: "libssh2_channel_setenv_ex – set an environment variable on the channel"
---

<p>libssh2_channel_setenv_ex – set an environment variable on the channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_setenv_ex(LIBSSH2_CHANNEL *channel,
                          char *varname, unsigned int varname_len,
                          const char *value, unsigned int value_len);
int
libssh2_channel_setenv(LIBSSH2_CHANNEL *channel,
                       char *varname, const char *value);</code></pre><h2>DESCRIPTION</h2>
<p><i>channel</i> - Previously opened channel instance such as returned by <b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
<p><i>varname</i> - Name of environment variable to set on the remote channel instance.</p>
<p><i>varname_len</i> - Length of passed varname parameter.</p>
<p><i>value</i> - Value to set varname to.</p>
<p><i>value_len</i> - Length of value parameter.</p>
<p>Set an environment variable in the remote channel's process space. Note that this does not make sense for all channel types and may be ignored by the server despite returning success.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p>
 <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_CHANNEL_REQUEST_DENIED</i> -</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
