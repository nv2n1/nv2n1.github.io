---

title: "libssh2_sftp_read(3)"
name: "libssh2_sftp_read"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_read/"
description: "libssh2_sftp_read – read data from an SFTP handle"
---

<p>libssh2_sftp_read – read data from an SFTP handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
ssize_t
libssh2_sftp_read(LIBSSH2_SFTP_HANDLE *handle,
                  char *buffer, size_t buffer_maxlen);</code></pre><h2>DESCRIPTION</h2>
<p><i>handle</i> is the SFTP File Handle as returned by <b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b></p>
<p><i>buffer</i> is a pointer to a pre-allocated buffer of at least</p>
<p><i>buffer_maxlen</i> bytes to read data into.</p>
<p>Reads a block of data from an LIBSSH2_SFTP_HANDLE. This method is modelled after the POSIX <b><a href="/docs/linux/man/2-read/">read</a>(2)</b> function and uses the same calling semantics. <b><a href="/docs/linux/man/3-libssh2_sftp_read/">libssh2_sftp_read</a>(3)</b> will attempt to read as much as possible however it may not fill all of buffer if the file pointer reaches the end or if further reads would cause the socket to block.</p> <h2>RETURN VALUE</h2>
<p>Number of bytes actually populated into buffer, or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SOCKET_TIMEOUT</i> -</p>
<p><i>LIBSSH2_ERROR_SFTP_PROTOCOL</i> - An invalid SFTP protocol response was received on the socket, or an SFTP operation caused an errorcode to be returned by the server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_sftp_read/">libssh2_sftp_read</a>(3)</b></p>
