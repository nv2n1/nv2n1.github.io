---

title: "libssh2_sftp_tell64(3)"
name: "libssh2_sftp_tell64"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_tell64/"
description: "libssh2_sftp_tell64 – get the current read/write position indicator for a file"
---

<p>libssh2_sftp_tell64 – get the current read/write position indicator for a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
libssh2_uint64_t
libssh2_sftp_tell64(LIBSSH2_SFTP_HANDLE *handle);</code></pre><h2>DESCRIPTION</h2>
<p><i>handle</i> - SFTP File Handle as returned by <b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b></p>
<p>Identify the current offset of the file handle's internal pointer.</p> <h2>RETURN VALUE</h2>
<p>Current offset from beginning of file in bytes.</p> <h2>AVAILABILITY</h2>
<p>Added in libssh2 1.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3),</b> <b><a href="/docs/linux/man/3-libssh2_sftp_tell/">libssh2_sftp_tell</a>(3)</b></p>
