---

title: "cpg_zcb_mcast_joined(3)"
name: "cpg_zcb_mcast_joined"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_zcb_mcast_joined/"
description: "cpg_mcast_joined – Multicasts a zero copy buffer to all groups joined to a handle"
---

<p>cpg_mcast_joined – Multicasts a zero copy buffer to all groups joined to a handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/uio.h&gt; #include &lt;corosync/cpg.h&gt;
int cpg_zcb_mcast_joined(cpg_handle_t handle, cpg_guarantee_t guarantee, const void *buffer,int msg_len );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_zcb_mcast_joined</b> function will multicast a zero copy buffer message to all the processes that have been joined with the <b><a href="/docs/linux/man/3-cpg_join/">cpg_join</a>(3)</b> function for the same group name. Messages that are sent to any of the groups joined to the parameter <i>handle</i> will be delivered to all subscribed processes in the system.</p>
<p>The argument <i>guarantee</i> requests a delivery guarantee for the message to be sent. The cpg_guarantee_t type is defined by:</p> <pre>typedef enum {
        CPG_TYPE_UNORDERED,     /* not implemented */
        CPG_TYPE_FIFO,          /* same as agreed */
        CPG_TYPE_AGREED,        /* implemented */
        CPG_TYPE_SAFE           /* not implemented */
} cpg_guarantee_t;
</pre> <p>The meanings of the cpg_guarantee_t typedef are:</p>
<dl> 
<dt><b>CPG_TYPE_UNORDERED</b></dt> 
<dd>Messages are guaranteed to be delivered, but with no particular order. This mode is unimplemented in the CPG library.</dd> 
<dt><b>CPG_TYPE_FIFO</b></dt> 
<dd>Messages are guaranteed to be delivered in first sent first delivery order. In fact, this guarantee is equivalent to the CPG_TYPE_AGREED guarantee.</dd> 
<dt><b>CPG_TYPE_AGREED</b></dt> 
<dd>All processors must agree on the order of delivery. If a message is sent from two or more processes at about the same time, the delivery will occur in the same order to all processes.</dd> 
<dt><b>CPG_TYPE_SAFE</b></dt> 
<dd>All processes must agree on the order of delivery. Further all processes must have a copy of the message before any delivery takes place. This mode is unimplemented in the CPG library.</dd>
</dl>
<p>The <i>msg</i> argument describes the zero copy buffer which is used to transmit a message. this buffer must be allocated by <b><a href="/docs/linux/man/3-cpg_zcb_alloc/">cpg_zcb_alloc</a>(3).</b></p>

<p>The <i>msg_len</i> argument describes the number of bytes to be transmitted in the zero copy buffer.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned.</p> <h2>ERRORS</h2>
<p>The errors are undocumented.</p> <h2>SEE ALSO</h2>
<p><b>cpg_overview</b>(3), <b><a href="/docs/linux/man/3-cpg_initialize/">cpg_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_finalize/">cpg_finalize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_fd_get/">cpg_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-cpg_dispatch/">cpg_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-cpg_join/">cpg_join</a></b>(3), <b><a href="/docs/linux/man/3-cpg_leave/">cpg_leave</a></b>(3), <b><a href="/docs/linux/man/3-cpg_mcast_joined/">cpg_mcast_joined</a></b>(3), <b><a href="/docs/linux/man/3-cpg_membership_get/">cpg_membership_get</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_alloc/">cpg_zcb_alloc</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_free/">cpg_zcb_free</a></b>(3) <b><a href="/docs/linux/man/3-cpg_zcb_mcast_joined/">cpg_zcb_mcast_joined</a></b>(3) <b><a href="/docs/linux/man/3-cpg_context_get/">cpg_context_get</a></b>(3) <b><a href="/docs/linux/man/3-cpg_context_set/">cpg_context_set</a></b>(3) <b><a href="/docs/linux/man/3-cpg_local_get/">cpg_local_get</a></b>(3)</p>

<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
