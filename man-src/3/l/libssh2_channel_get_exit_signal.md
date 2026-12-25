---

title: "libssh2_channel_get_exit_signal(3)"
name: "libssh2_channel_get_exit_signal"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_channel_get_exit_signal/"
description: "libssh2_channel_get_exit_signal – get the remote exit signal"
---

<p>libssh2_channel_get_exit_signal – get the remote exit signal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_channel_get_exit_signal(LIBSSH2_CHANNEL *channel,
                                char **exitsignal, size_t *exitsignal_len,
                                char **errmsg, size_t *errmsg_len,
                                char **langtag, size_t *langtag_len);</code></pre><h2>DESCRIPTION</h2>
<p><i>channel</i> - Closed channel stream to retrieve exit signal from.</p>
<p><i>exitsignal</i> - If not NULL, is populated by reference with the exit signal (without leading &quot;SIG&quot;). Note that the string is stored in a newly allocated buffer. If the remote program exited cleanly, the referenced string pointer will be set to NULL.</p>
<p><i>exitsignal_len</i> - If not NULL, is populated by reference with the length of exitsignal.</p>
<p><i>errmsg</i> - If not NULL, is populated by reference with the error message (if provided by remote server, if not it will be set to NULL). Note that the string is stored in a newly allocated buffer.</p>
<p><i>errmsg_len</i> - If not NULL, is populated by reference with the length of errmsg.</p>
<p><i>langtag</i> - If not NULL, is populated by reference with the language tag (if provided by remote server, if not it will be set to NULL). Note that the string is stored in a newly allocated buffer.</p>
<p><i>langtag_len</i> - If not NULL, is populated by reference with the length of langtag.</p> <h2>RETURN VALUE</h2>
<p>Numeric error code corresponding to the the Error Code constants.</p>
