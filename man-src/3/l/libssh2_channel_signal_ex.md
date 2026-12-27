---
title: "libssh2_channel_signal_ex(3)"
name: "libssh2_channel_signal_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_signal_ex/"
description: "libssh2_channel_signal_ex – Send a signal to process previously opened on channel."
---

<p>libssh2_channel_signal_ex -- Send a signal to process previously opened on channel.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_signal_ex(LIBSSH2_CHANNEL *channel,
                          const char *signame,
                          size_t signame_len)</code></pre><h2>DESCRIPTION</h2>
<p>A signal can be delivered to the remote process/service. Some servers or systems may not implement signals, in which case they will probably ignore this message.</p>
<p><i>channel</i> - Previously opened channel instance such as returned by <b><a href="/docs/linux/man/3-libssh2_channel_open_ex/">libssh2_channel_open_ex</a>(3)</b></p>
<p><i>signame</i> - The signal name is the same as the signal name constant, without the leading &quot;SIG&quot;.</p>
<p><i>signame_len</i> - Length of passed signal name parameter.</p>
<p>There is also a macro <i>libssh2_channel_signal(channel, signame)</i> that supplies the strlen of the signame.</p> <h2>RETURN VALUE</h2>
<p>Normal channel error codes. LIBSSH2_ERROR_EAGAIN when it would block.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_channel_get_exit_signal/">libssh2_channel_get_exit_signal</a>(3)</b></p>
