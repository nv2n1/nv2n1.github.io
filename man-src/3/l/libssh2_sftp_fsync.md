---
title: "libssh2_sftp_fsync(3)"
name: "libssh2_sftp_fsync"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_fsync/"
description: "libssh2_sftp_fsync – synchronize file to disk"
---

<p>libssh2_sftp_fsync – synchronize file to disk</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
int
libssh2_sftp_fsync(LIBSSH2_SFTP_HANDLE *handle)</code></pre><h2>DESCRIPTION</h2>
<p>This function causes the remote server to synchronize the file data and metadata to disk (like <a href="/docs/linux/man/2-fsync/">fsync</a>(2)).</p>
<p>For this to work requires fsync@openssh.com support on the server.</p>
<p><i>handle</i> - SFTP File Handle as returned by <b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b></p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success or negative on failure. If used in non-blocking mode, it returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SFTP_PROTOCOL</i> - An invalid SFTP protocol response was received on the socket, or an SFTP operation caused an errorcode to be returned by the server. In particular, this can be returned if the SSH server does not support the fsync operation: the SFTP subcode <i>LIBSSH2_FX_OP_UNSUPPORTED</i> will be returned in this case.</p> <h2>AVAILABILITY</h2>
<p>Added in libssh2 1.4.4 and OpenSSH 6.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fsync/">fsync</a>(2)</b></p>
