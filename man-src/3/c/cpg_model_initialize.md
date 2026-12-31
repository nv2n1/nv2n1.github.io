---

title: "cpg_model_initialize(3)"
name: "cpg_model_initialize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_model_initialize/"
description: "cpg_model_initialize – Create a new connection to the CPG service"
---

<p>cpg_model_initialize – Create a new connection to the CPG service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
cs_error_t cpg_model_initialize(cpg_handle_t *handle, cpg_model_t model, cpg_model_data_t *model_data, void *context);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_model_initialize</b> function is used to initialize a connection to the closed process groups API.</p>
<p>Each application may have several connections to the CPG API. Each application uses the <i>handle</i> argument to uniquely identify the connection. The <i>handle</i> argument is then used in other function calls to identify the connection to be used for communication with the CPG service.</p>
<p>Argument <i>model</i> is used to explicitly choose set of callbacks and internal parameters. Currently only model <i>CPG_MODEL_V1</i> is defined.</p>
<p>Callbacks and internal parameters are passed by <i>model_data</i> argument. This is casted pointer (idea is similar as in sockaddr function) to one of structures corresponding to chosen model. Currently only <i>cpg_model_v1_data_t</i> is needed.</p> <h2>MODEL_V1</h2>
<p>The <i>MODEL_V1</i> is backwards compatible with original callbacks initialized by <i>cpg_initialize</i> but new callback <i>cpg_totem_confchg_fn</i> is defined.</p>
<p>Every time an CPG event occurs within the joined group, one of the callbacks specified by the argument <i>callbacks</i> is called. The callback functions are described by the following type definitions:</p> <pre>typedef void (*cpg_deliver_fn_t) (
        cpg_handle_t handle,
        const struct cpg_name *group_name,
        uint32_t nodeid,
        uint32_t pid,
        const void *msg,
        size_t msg_len);
typedef void (*cpg_confchg_fn_t) (
        cpg_handle_t handle,
        const struct cpg_name *group_name,
        const struct cpg_address *member_list, size_t member_list_entries,
        const struct cpg_address *left_list, size_t left_list_entries,
        const struct cpg_address *joined_list, size_t joined_list_entries);
typedef void (*cpg_totem_confchg_fn_t) (
        cpg_handle_t handle,
        struct cpg_ring_id ring_id,
        uint32_t member_list_entries,
        const uint32_t *member_list);
</pre> <p>The <i>cpg_model_v1_data_t</i> structure is defined as:</p> <pre>typedef struct {
        cpg_model_t model;
        cpg_deliver_fn_t cpg_deliver_fn;
        cpg_confchg_fn_t cpg_confchg_fn;
        cpg_totem_confchg_fn_t cpg_totem_confchg_fn;
        unsigned int flags;
} cpg_model_v1_data_t;
</pre> <p>When a configuration change occurs or a message is to be delivered one of the callbacks is called from the <b>cpg_dispatch()</b> function. If a configuration change occurs, <i>cpg_confchg_fn</i> is called. If a delivery of a message occurs, <i>cpg_deliver_fn</i> is called. When totem membership change occurs, <i>cpg_totem_confchg_fn</i> is called. You can OR <i>CPG_MODEL_V1_DELIVER_INITIAL_TOTEM_CONF</i> constant to flags to get callback after first confchg event.</p>
<p>The <i>cpg_address</i> structure is defined</p> <pre>struct cpg_address {
        unsigned int nodeid;
        unsigned int pid;
        unsigned int reason;
};
</pre> <p>where nodeid is a 32 bit unique node identifier, pid is the process ID of the process that has joined/left the group or sent the message, and reason is an integer code indicating why the node joined/left the group (this value is not set for the member_list items).</p> <pre>CPG_REASON_JOIN      - the process joined a group using cpg_join().
CPG_REASON_LEAVE     - the process left a group using cpg_leave()
CPG_REASON_NODEDOWN  - the process left a group because the node left the cluster.
CPG_REASON_NODEUP    - the process joined a group because it was already a member of a group on a node that has just joined the cluster
CPG_REASON_PROCDOWN  - the process left a group without calling cpg_leave()
CPG_REASON_UNDEFINED - a special value used for the member_list items
</pre> <p>The <i>cpg_ring_id</i> structure is defined</p> <pre>struct cpg_ring_id {
        uint32_t nodeid;
        uint64_t seq;
};
</pre> <p>where <i>nodeid</i> is the current Totem leader and <i>seq</i> is an increasing number.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned.</p> <h2>ERRORS</h2>
<p>The errors are undocumented.</p> <h2>SEE ALSO</h2>
<p><b>cpg_overview</b>(3), <b><a href="/docs/linux/man/3-cpg_initialize/">cpg_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_finalize/">cpg_finalize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_fd_get/">cpg_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-cpg_dispatch/">cpg_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-cpg_join/">cpg_join</a></b>(3), <b><a href="/docs/linux/man/3-cpg_leave/">cpg_leave</a></b>(3), <b><a href="/docs/linux/man/3-cpg_mcast_joined/">cpg_mcast_joined</a></b>(3), <b><a href="/docs/linux/man/3-cpg_membership_get/">cpg_membership_get</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_alloc/">cpg_zcb_alloc</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_free/">cpg_zcb_free</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_mcast_joined/">cpg_zcb_mcast_joined</a></b>(3) <b><a href="/docs/linux/man/3-cpg_context_get/">cpg_context_get</a></b>(3) <b><a href="/docs/linux/man/3-cpg_context_set/">cpg_context_set</a></b>(3) <b><a href="/docs/linux/man/3-cpg_local_get/">cpg_local_get</a></b>(3) <b><a href="/docs/linux/man/3-cpg_model_initialize/">cpg_model_initialize</a></b>(3)</p>

<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
