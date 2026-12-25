---

title: "libssh2_sftp_close_handle(3)"
name: "libssh2_sftp_close_handle"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_close_handle/"
description: "libssh2_sftp_close_handle – close filehandle"
---

<p>libssh2_sftp_close_handle – close filehandle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
int
libssh2_sftp_close_handle(LIBSSH2_SFTP_HANDLE *handle);
int
libssh2_sftp_close(LIBSSH2_SFTP_HANDLE *handle);
int
libssh2_sftp_closedir(LIBSSH2_SFTP_HANDLE *handle);</code></pre><h2>DESCRIPTION</h2>
<p><i>handle</i> - SFTP File Handle as returned by <b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b> or <b><a href="/docs/linux/man/3-libssh2_sftp_opendir/">libssh2_sftp_opendir</a>(3)</b> (which is a macro).</p>
<p>Close an active LIBSSH2_SFTP_HANDLE. Because files and directories share the same underlying storage mechanism these methods may be used interchangeably. <b><a href="/docs/linux/man/3-libssh2_sftp_close/">libssh2_sftp_close</a>(3)</b> and <b><a href="/docs/linux/man/3-libssh2_sftp_closedir/">libssh2_sftp_closedir</a>(3)</b> are macros for <b><a href="/docs/linux/man/3-libssh2_sftp_close_handle/">libssh2_sftp_close_handle</a>(3)</b>.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SOCKET_TIMEOUT</i> -</p>
<p><i>LIBSSH2_ERROR_SFTP_PROTOCOL</i> - An invalid SFTP protocol response was received on the socket, or an SFTP operation caused an errorcode to be returned by the server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b></p>
