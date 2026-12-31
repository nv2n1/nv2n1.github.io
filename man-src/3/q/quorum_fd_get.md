---
title: "quorum_fd_get(3)"
name: "quorum_fd_get"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quorum_fd_get/"
description: "quorum_fd_get – Dispatches callbacks from the quorum service"
---

<p>quorum_fd_get – Dispatches callbacks from the quorum service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/quorum.h&gt;
int quorum_fd_get(quorum_handle_t handle, int *fd);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>quorum_fd_get</b> function is used to retrieve the file descriptor that may be used with the poll system call to determine when <b><a href="/docs/linux/man/3-quorum_dispatch/">quorum_dispatch</a>(3)</b> won't block. The <i>handle</i> argument may not be used directly with <b>poll</b> because it is not the file descriptor, but instead an internal identifier used by the quorum library.</p> <h2>RETURN VALUE</h2>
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
<p><b>quorum_overview</b>(3), <b><a href="/docs/linux/man/3-quorum_initialize/">quorum_initialize</a></b>(3), <b>quorum_model_initialize</b>(3), <b><a href="/docs/linux/man/3-quorum_finalize/">quorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-quorum_getquorate/">quorum_getquorate</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstart/">quorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstop/">quorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-quorum_dispatch/">quorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_set/">quorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_get/">quorum_context_get</a></b>(3)</p>
