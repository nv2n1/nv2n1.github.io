---

title: "cpg_join(3)"
name: "cpg_join"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_join/"
description: "cpg_join – Joins one or more groups in the CPG library"
---

<p>cpg_join – Joins one or more groups in the CPG library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
int cpg_join(cpg_handle_t handle, struct cpg_name *group);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_join</b> function is used to join one group. When a group is joined, the <b><a href="/docs/linux/man/3-cpg_mcast_joined/">cpg_mcast_joined</a>(3)</b> is called internally to multicast to the groups joined in the argument <i>handle.</i> The process will also get notifications of other processes joining and leaving the group. Messages that are sent to any of the groups joined to the parameter <i>handle</i> will be delivered by <b><a href="/docs/linux/man/3-cpg_dispatch/">cpg_dispatch</a>(3).</b></p>
<p>This function may be only be called once for each handle. When a group has been joined the process will start to receive callbacks relating to messages sent from members of the group or notifications of processes joining or leaving the group.</p>
<p>Note that more than one process on each node can join a CPG group and each will receive its own copy of any messages sent using <i>cpg_mcast_joined()</i> and its own confchg callback.</p>
<p>The argument <i>group</i> is used to specify the group to join.</p>

<p>The <i>groups</i> argument is of the type struct cpg_name which is defined by the structure:</p>
 <pre>struct cpg_name {
        int length;
        char value[128];
};
</pre> <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, CS_ERR_INVALID_PARAM if the handle is already joined to a group.</p> <h2>ERRORS</h2>
<p>Not all errors are documented.</p> <h2>SEE ALSO</h2>
<p><b>cpg_overview</b>(3), <b><a href="/docs/linux/man/3-cpg_initialize/">cpg_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_finalize/">cpg_finalize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_fd_get/">cpg_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-cpg_dispatch/">cpg_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-cpg_join/">cpg_join</a></b>(3), <b><a href="/docs/linux/man/3-cpg_leave/">cpg_leave</a></b>(3), <b><a href="/docs/linux/man/3-cpg_mcast_joined/">cpg_mcast_joined</a></b>(3), <b><a href="/docs/linux/man/3-cpg_membership_get/">cpg_membership_get</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_alloc/">cpg_zcb_alloc</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_free/">cpg_zcb_free</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_mcast_joined/">cpg_zcb_mcast_joined</a></b>(3) <b><a href="/docs/linux/man/3-cpg_context_get/">cpg_context_get</a></b>(3) <b><a href="/docs/linux/man/3-cpg_context_set/">cpg_context_set</a></b>(3) <b><a href="/docs/linux/man/3-cpg_local_get/">cpg_local_get</a></b>(3)</p>

<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
