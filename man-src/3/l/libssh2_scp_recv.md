---

title: "libssh2_scp_recv(3)"
name: "libssh2_scp_recv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_scp_recv/"
description: "libssh2_scp_recv – request a remote file via SCP"
---

<p>libssh2_scp_recv – request a remote file via SCP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
LIBSSH2_CHANNEL *
libssh2_scp_recv(LIBSSH2_SESSION *session, const char *path, struct stat *sb);</code></pre><h2>DESCRIPTION</h2>
<p>This function is <b>DEPRECATED</b> in 1.7.0. Use the <i>libssh2_scp_recv2(3)</i> function instead!</p>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>path</i> - Full path and filename of file to transfer. That is the remote file name.</p>
<p><i>sb</i> - Populated with remote file's size, mode, mtime, and atime</p>
<p>Request a file from the remote host via SCP.</p> <h2>RETURN VALUE</h2>
<p>Pointer to a newly allocated LIBSSH2_CHANNEL instance, or NULL on errors.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SCP_PROTOCOL</i> -</p>
<p><i>LIBSSH2_ERROR_EAGAIN</i> - Marked for non-blocking I/O but the call would block.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
