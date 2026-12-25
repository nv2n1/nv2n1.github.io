---

title: "libssh2_channel_window_write_ex(3)"
name: "libssh2_channel_window_write_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_window_write_ex/"
description: "libssh2_channel_window_write_ex – Check the status of the write window"
---

<p>libssh2_channel_window_write_ex – Check the status of the write window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
unsigned long
libssh2_channel_window_write_ex(LIBSSH2_CHANNEL *channel,
                                unsigned long *window_size_initial)</code></pre><h2>DESCRIPTION</h2>
<p>Check the status of the write window Returns the number of bytes which may be safely written on the channel without blocking. 'window_size_initial' (if passed) will be populated with the size of the initial window as defined by the channel_open request</p> <h2>RETURN VALUE</h2>
<p>Number of bytes which may be safely written on the channel without blocking.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_window_read_ex/">libssh2_channel_window_read_ex</a>(3),</b> <b><a href="/docs/linux/man/3-libssh2_channel_receive_window_adjust/">libssh2_channel_receive_window_adjust</a>(3)</b></p>
