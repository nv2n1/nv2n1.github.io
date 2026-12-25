---

title: "libssh2_channel_handle_extended_data(3)"
name: "libssh2_channel_handle_extended_data"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_handle_extended_data/"
description: "libssh2_channel_handle_extended_data – set extended data handling mode"
---

<p>libssh2_channel_handle_extended_data – set extended data handling mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
void
libssh2_channel_handle_extended_data(LIBSSH2_CHANNEL *channel,
                                     int ignore_mode);</code></pre><h2>DESCRIPTION</h2>
<p>This function is <b>DEPRECATED</b> in 1.1.0. Use the <i><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data2/">libssh2_channel_handle_extended_data2</a>(3)</i> function instead!</p>
<p><i>channel</i> - Active channel stream to change extended data handling on.</p>
<p><i>ignore_mode</i> - One of the three LIBSSH2_CHANNEL_EXTENDED_DATA_* Constants. <br/> <b>LIBSSH2_CHANNEL_EXTENDED_DATA_NORMAL</b>: Queue extended data for eventual reading <br/> <b>LIBSSH2_CHANNEL_EXTENDED_DATA_MERGE</b>: Treat extended data and ordinary data the same. Merge all substreams such that calls to <i><a href="/docs/linux/man/3-libssh2_channel_read/">libssh2_channel_read</a>(3)</i> will pull from all substreams on a first-in/first-out basis. <br/> <b>LIBSSH2_CHANNEL_EXTENDED_DATA_IGNORE</b>: Discard all extended data as it arrives.</p>
<p>Change how a channel deals with extended data packets. By default all extended data is queued until read by <i><a href="/docs/linux/man/3-libssh2_channel_read_ex/">libssh2_channel_read_ex</a>(3)</i></p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_handle_extended_data2/">libssh2_channel_handle_extended_data2</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_channel_read_ex/">libssh2_channel_read_ex</a>(3)</b></p>
