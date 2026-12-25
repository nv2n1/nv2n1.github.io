---

title: "libssh2_sftp_mkdir_ex(3)"
name: "libssh2_sftp_mkdir_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_mkdir_ex/"
description: "libssh2_sftp_mkdir_ex – create a directory on the remote file system"
---

<p>libssh2_sftp_mkdir_ex – create a directory on the remote file system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
int
libssh2_sftp_mkdir_ex(LIBSSH2_SFTP *sftp,
                      const char *path, unsigned int path_len,
                      long mode);
int
libssh2_sftp_mkdir(LIBSSH2_SFTP *sftp,
                   const char *path,
                   long mode);</code></pre><h2>DESCRIPTION</h2>
<p><i>sftp</i> - SFTP instance as returned by <b><a href="/docs/linux/man/3-libssh2_sftp_init/">libssh2_sftp_init</a>(3)</b></p>
<p><i>path</i> - full path of the new directory to create. Note that the new directory's parents must all exist prior to making this call.</p>
<p><i>path_len</i> - length of the full path of the new directory to create.</p>
<p><i>mode</i> - directory creation mode (e.g. 0755).</p>
<p>Create a directory on the remote file system.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SOCKET_TIMEOUT</i> -</p>
<p><i>LIBSSH2_ERROR_SFTP_PROTOCOL</i> - An invalid SFTP protocol response was received on the socket, or an SFTP operation caused an errorcode to be returned by the server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b></p>
