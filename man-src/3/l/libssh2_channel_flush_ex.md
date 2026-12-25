---

title: "libssh2_channel_flush_ex(3)"
name: "libssh2_channel_flush_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_flush_ex/"
description: "libssh2_channel_flush_ex – flush a channel"
---

<p>libssh2_channel_flush_ex – flush a channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_flush_ex(LIBSSH2_CHANNEL *channel, int streamid);
int
libssh2_channel_flush(LIBSSH2_CHANNEL *channel);
int
libssh2_channel_flush_stderr(LIBSSH2_CHANNEL *channel);</code></pre><h2>DESCRIPTION</h2>
<p><i>channel</i> - Active channel stream to flush.</p>
<p><i>streamid</i> - Specific substream number to flush. Groups of substreams may be flushed by passing on of the following Constants. <br/> <b>LIBSSH2_CHANNEL_FLUSH_EXTENDED_DATA</b>: Flush all extended data substreams <br/> <b>LIBSSH2_CHANNEL_FLUSH_ALL</b>: Flush all substreams</p>
<p>Flush the read buffer for a given channel instance. Individual substreams may be flushed by number or using one of the provided macros.</p> <h2>RETURN VALUE</h2>
<p>Return the number of bytes flushed or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p>
