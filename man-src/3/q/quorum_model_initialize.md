---
title: "quorum_model_initialize(3)"
name: "quorum_model_initialize"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quorum_model_initialize/"
description: "quorum_model_initialize – Create a new connection to the Quorum service"
---

<p>quorum_model_initialize – Create a new connection to the Quorum service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/quorum.h&gt;
cs_error_t quorum_model_initialize(quorum_handle_t *handle, quorum_model_t model, quorum_model_data_t *model_data, uint32_t *quorum_type,void *context);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>quorum_model_initialize</b> function is an enhanced way to initialize a connection to the quorum API.</p>
<p>Each application may have several connections to the quorum API. Each application uses the <i>handle</i> argument to uniquely identify the connection. The <i>handle</i> argument is then used in other function calls to identify the connection to be used for communication with the quorum service.</p>
<p>The <i>model</i> is used to explicitly choose set of callbacks and internal parameters. Currently two models <i>QUORUM_MODEL_V0</i> and <i>QUORUM_MODEL_V1</i> are defined. <i>QUORUM_MODEL_V0</i> exists only for compatibility reasons with <b><a href="/docs/linux/man/3-quorum_initialize/">quorum_initialize</a>(3)</b> function and it is not recommended to be used as an argument for <b>quorum_model_initialize(3).</b></p>
<p>The Following description is focused only on <i>QUORUM_MODEL_V1</i> model.</p>

<p>Every time the voting configuration changes (eg a node joins or leave the cluster) or the quorum status changes the quorum callback is called. The quorum callback function is described by the following type definitions:</p>

<pre>typedef void (*quorum_v1_quorum_notification_fn_t) (
        quorum_handle_t handle,
        uint32_t quorate,
        struct quorum_ring_id ring_id,
        uint32_t member_list_entries,
        const uint32_t *member_list
);</pre>
<p>Also every time when membership configuration changes (eg a node joins or leave the cluster) the node list change callback is called before the quorum callback. The node list change callback function is described by the following type definitions:</p>

<pre>typedef void (*quorum_v1_nodelist_notification_fn_t) (
        quorum_handle_t handle,
        struct quorum_ring_id ring_id,
        uint32_t member_list_entries,
        const uint32_t *member_list,
        uint32_t joined_list_entries,
        const uint32_t *joined_list,
        uint32_t left_list_entries,
        const uint32_t *left_list
);</pre>
<p>The <i>model_data</i> argument for <i>QUORUM_MODEL_V1</i> is of the type:</p>

<pre>typedef struct {
        quorum_model_t model;
        quorum_v1_quorum_notification_fn_t quorum_notify_fn;
        quorum_v1_nodelist_notification_fn_t nodelist_notify_fn;
} quorum_model_v1_data_t;</pre>
<p>It's not required (nor recommended) to set <i>model</i> field in the structure. It is also fine if only some of notification callbacks are used (only these events will be delivered then).</p>

<p>The <i>quorum_type</i> argument is set to:</p>

<pre>#define QUORUM_FREE     0
#define QUORUM_SET      1</pre>
<p><i>QUORUM_FREE</i> value means that no quorum algorithm is loaded and that no callbacks will take place.</p>
<p><i>QUORUM_SET</i> value means that one quorum algorithm is configured and that callbacks will take place.</p>
<p>The <i>context</i> argument sets context same way as <b><a href="/docs/linux/man/3-quorum_context_set/">quorum_context_set</a>(3).</b></p>
<p>When a configuration change occurs, the callback is called from the <b><a href="/docs/linux/man/3-quorum_dispatch/">quorum_dispatch</a>(3)</b> function.</p> <h2>RETURN VALUE</h2>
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
<p><b>quorum_overview</b>(3), <b><a href="/docs/linux/man/3-quorum_initialize/">quorum_initialize</a></b>(3), <b><a href="/docs/linux/man/3-quorum_finalize/">quorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-quorum_getquorate/">quorum_getquorate</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstart/">quorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-quorum_trackstop/">quorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-quorum_fd_get/">quorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-quorum_dispatch/">quorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_set/">quorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-quorum_context_get/">quorum_context_get</a></b>(3)</p>
