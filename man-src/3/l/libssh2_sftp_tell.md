---

title: "libssh2_sftp_tell(3)"
name: "libssh2_sftp_tell"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_tell/"
description: "libssh2_sftp_tell – get the current read/write position indicator for a file"
---

<p>libssh2_sftp_tell – get the current read/write position indicator for a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
size_t
libssh2_sftp_tell(LIBSSH2_SFTP_HANDLE *handle);</code></pre><h2>DESCRIPTION</h2>
<p><i>handle</i> - SFTP File Handle as returned by <b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3)</b>.</p>
<p>Returns the current offset of the file handle's internal pointer. Note that this is now deprecated. Use the newer <b><a href="/docs/linux/man/3-libssh2_sftp_tell64/">libssh2_sftp_tell64</a>(3)</b> instead!</p> <h2>RETURN VALUE</h2>
<p>Current offset from beginning of file in bytes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_sftp_open_ex/">libssh2_sftp_open_ex</a>(3),</b> <b><a href="/docs/linux/man/3-libssh2_sftp_tell64/">libssh2_sftp_tell64</a>(3)</b></p>
