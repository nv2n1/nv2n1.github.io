---

title: "libssh2_channel_eof(3)"
name: "libssh2_channel_eof"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_eof/"
description: "libssh2_channel_eof – check a channel's EOF status"
---

<p>libssh2_channel_eof – check a channel's EOF status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_eof(LIBSSH2_CHANNEL *channel);</code></pre><h2>DESCRIPTION</h2>
<p><i>channel</i> - active channel stream to set closed status on.</p>
<p>Check if the remote host has sent an EOF status for the selected stream.</p> <h2>RETURN VALUE</h2>
<p>Returns 1 if the remote host has sent EOF, otherwise 0. Negative on failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_close/">libssh2_channel_close</a>(3)</b></p>
