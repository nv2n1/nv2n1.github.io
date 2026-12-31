---
title: "quorum_trackstart(3)"
name: "quorum_trackstart"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quorum_trackstart/"
description: "quorum_trackstart – Enable callbacks notification."
---

<p>quorum_trackstart – Enable callbacks notification.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/quorum.h&gt;
int quorum_trackstart(quorum_handle_t *handle, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>quorum_trackstart</b> function is used to enable callbacks notification from the quorum API.</p>
<p>Every time the voting configuration changes (eg a node joins or leave the cluster) or the quorum status change, the notification is queued.</p>
<p>The notification is dispatched via <b>quorum_dispatch()</b> function that will execute the callback.</p>
<p>The <i>flags</i> argument is defined by one or more of the following values and values can be bitwise-or'd</p>

<pre>#define CS_TRACK_CURRENT      0x01
#define CS_TRACK_CHANGES      0x02
#define CS_TRACK_CHANGES_ONLY 0x04</pre> <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned.</p> <h2>ERRORS</h2>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
 <h2>SEE ALSO</h2>
<p><b>quorum_overview</b>(3), <b><a href="/docs/linux/man/3-quorum_initialize/">quorum_initialize</a></b>(3), <b>quorum_model_initialize</b>(3), <b><a href="/docs/linux/man/3-quorum_finalize/">quorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-quorum_getquorate/">quorum_getquorate</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstop/">quorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-quorum_fd_get/">quorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-quorum_dispatch/">quorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_set/">quorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_get/">quorum_context_get</a></b>(3)</p>
