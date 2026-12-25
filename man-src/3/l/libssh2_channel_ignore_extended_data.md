---

title: "libssh2_channel_ignore_extended_data(3)"
name: "libssh2_channel_ignore_extended_data"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_ignore_extended_data/"
description: "libssh2_channel_ignore_extended_data – convenience macro for libssh2_channel_handle_extended_data(3) calls"
---

<p>libssh2_channel_ignore_extended_data – convenience macro for <i><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data/">libssh2_channel_handle_extended_data</a>(3)</i> calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
void
libssh2_channel_ignore_extended_data(LIBSSH2_CHANNEL *channel,
                                     int ignore_mode);</code></pre><h2>DESCRIPTION</h2>
<p>This function is <b>DEPRECATED</b> in 0.3.0. Use the <i><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data2/">libssh2_channel_handle_extended_data2</a>(3)</i> function instead!</p>
<p>This is a macro defined in a public libssh2 header file that is using the underlying function <i><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data/">libssh2_channel_handle_extended_data</a>(3)</i>.</p> <h2>RETURN VALUE</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data/">libssh2_channel_handle_extended_data</a>(3)</i></p> <h2>ERRORS</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data/">libssh2_channel_handle_extended_data</a>(3)</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data/">libssh2_channel_handle_extended_data</a>(3)</b></p>
