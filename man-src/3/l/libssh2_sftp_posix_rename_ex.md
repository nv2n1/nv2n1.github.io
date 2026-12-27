---
title: "libssh2_sftp_posix_rename_ex(3)"
name: "libssh2_sftp_posix_rename_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_posix_rename_ex/"
description: "libssh2_sftp_posix_rename_ex – rename an SFTP file using POSIX semantics"
---

<p>libssh2_sftp_posix_rename_ex – rename an SFTP file using POSIX semantics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
int
libssh2_sftp_posix_rename_ex(LIBSSH2_SFTP *sftp,
                             const char *source_filename,
                             size_t source_filename_len,
                             const char *dest_filename,
                             size_t dest_filename_len);</code></pre><h2>DESCRIPTION</h2>
<p><i>sftp</i> - SFTP instance as returned by <b><a href="/docs/linux/man/3-libssh2_sftp_init/">libssh2_sftp_init</a>(3)</b></p>
<p><i>sourcefile</i> - Path and name of the existing filesystem entry</p>
<p><i>sourcefile_len</i> - Length of the path and name of the existing filesystem entry</p>
<p><i>destfile</i> - Path and name of the target filesystem entry</p>
<p><i>destfile_len</i> - Length of the path and name of the target filesystem entry</p>
<p>This function implements the posix-rename@openssh.com extension, which is useful when, for example, moving files across filesystems on a remote server. SSH_FXP_RENAME does not specify a specific implementation, but many servers will attempt to user hard links when moving files using SSH_FXP_RENAME.</p>
<p>If the server does not support posix-rename@openssh.com, this function will return LIBSSH2_FX_OP_UNSUPPORTED and you can call libssh2_sftp_rename_ex (3) as a backup.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_FX_OP_UNSUPPORTED</i> - Server does not support posix-rename@openssh.com</p>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SOCKET_TIMEOUT</i> -</p>
<p><i>LIBSSH2_ERROR_SFTP_PROTOCOL</i> - An invalid SFTP protocol response was received on the socket, or an SFTP operation caused an errorcode to be returned by the server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_sftp_init/">libssh2_sftp_init</a>(3)</b></p>
