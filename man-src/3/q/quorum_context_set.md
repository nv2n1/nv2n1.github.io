---
title: "quorum_context_set(3)"
name: "quorum_context_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quorum_context_set/"
description: "quorum_context_set – Sets the context variable for a QUORUM instance"
---

<p>quorum_context_set – Sets the context variable for a QUORUM instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/quorum.h&gt;
int quorum_context_set(quorum_handle_t handle, void *context);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>quorum_context_set</b> function is used to set the context variable for a quorum instance. It has no meaning inside libquorum itself and will not be touched by the library. It can be retrieved using <b><a href="/docs/linux/man/3-quorum_context_get/">quorum_context_get</a>(3)</b></p> <h2>RETURN VALUE</h2>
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
<p><b>quorum_overview</b>(3), <b><a href="/docs/linux/man/3-quorum_initialize/">quorum_initialize</a></b>(3), <b>quorum_model_initialize</b>(3), <b><a href="/docs/linux/man/3-quorum_finalize/">quorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-quorum_getquorate/">quorum_getquorate</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstart/">quorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstop/">quorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-quorum_fd_get/">quorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-quorum_dispatch/">quorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_get/">quorum_context_get</a></b>(3)</p>
