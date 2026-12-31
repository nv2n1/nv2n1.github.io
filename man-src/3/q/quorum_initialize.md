---
title: "quorum_initialize(3)"
name: "quorum_initialize"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quorum_initialize/"
description: "quorum_initialize – Create a new connection to the Quorum service"
---

<p>quorum_initialize – Create a new connection to the Quorum service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/quorum.h&gt;
int quorum_initialize(quorum_handle_t *handle, quorum_callbacks_t *callbacks, uint32_t *quorum_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>quorum_initialize</b> function is used to initialize a connection to the quorum API.</p>
<p>Each application may have several connections to the quorum API. Each application uses the <i>handle</i> argument to uniquely identify the connection. The <i>handle</i> argument is then used in other function calls to identify the connection to be used for communication with the quorum service.</p>
<p>Every time the voting configuration changes (eg a node joins or leave the cluster) or the quorum status change, the callback is called. The callback function is described by the following type definitions:</p>

<pre>typedef void (*quorum_notification_fn_t) (
        quorum_handle_t handle,
        uint32_t quorate,
        uint64_t ring_seq,
        uint32_t view_list_entries,
        uint32_t *view_list
        );</pre>
<p>The <i>callbacks</i> argument is of the type:</p>

<pre>typedef struct {
        quorum_notification_fn_t quorum_notify_fn;
} quorum_callbacks_t;</pre>
<p>The <i>quorum_type</i> argument is set to:</p>

<pre>#define QUORUM_FREE     0
#define QUORUM_SET      1</pre>
<p><i>QUORUM_FREE</i> value means that no quorum algorithm is loaded and that no callbacks will take place.</p>
<p><i>QUORUM_SET</i> value means that one quorum algorithm is configured and that callbacks will take place.</p>
<p>When a configuration change occurs, the callback is called from the <b>quorum_dispatch()</b> function.</p> <h2>RETURN VALUE</h2>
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
<p><b>quorum_overview</b>(3), <b>quorum_model_initialize</b>(3), <b><a href="/docs/linux/man/3-quorum_finalize/">quorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-quorum_getquorate/">quorum_getquorate</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstart/">quorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstop/">quorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-quorum_fd_get/">quorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-quorum_dispatch/">quorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_set/">quorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_get/">quorum_context_get</a></b>(3)</p>
