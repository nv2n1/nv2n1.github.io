---

title: "libssh2_scp_send64(3)"
name: "libssh2_scp_send64"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_scp_send64/"
description: "libssh2_scp_send64 – Send a file via SCP"
---

<p>libssh2_scp_send64 – Send a file via SCP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
LIBSSH2_CHANNEL *
libssh2_scp_send64(LIBSSH2_SESSION *session, const char *path, int mode,
                   libssh2_uint64_t size, time_t mtime, time_t atime);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>path</i> - Full path and filename of file to transfer to. That is the remote file name.</p>
<p><i>mode</i> - File access mode to create file with</p>
<p><i>size</i> - Size of file being transmitted (Must be known ahead of time). Note that this needs to be passed on as variable type libssh2_uint64_t. This type is 64 bit on modern operating systems and compilers.</p>
<p><i>mtime</i> - mtime to assign to file being created</p>
<p><i>atime</i> - atime to assign to file being created (Set this and mtime to zero to instruct remote host to use current time).</p>
<p>Send a file to the remote host via SCP.</p> <h2>RETURN VALUE</h2>
<p>Pointer to a newly allocated LIBSSH2_CHANNEL instance, or NULL on errors.</p>
 <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SCP_PROTOCOL</i> -</p>
<p><i>LIBSSH2_ERROR_EAGAIN</i> - Marked for non-blocking I/O but the call would block.</p> <h2>AVAILABILITY</h2>
<p>This function was added in libssh2 1.2.6 and is meant to replace the former <i><a href="/docs/linux/man/3-libssh2_scp_send_ex/">libssh2_scp_send_ex</a>(3)</i> function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
