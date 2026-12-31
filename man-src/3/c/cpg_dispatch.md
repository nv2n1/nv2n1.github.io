---

title: "cpg_dispatch(3)"
name: "cpg_dispatch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_dispatch/"
description: "cpg_dispatch – Dispatches callbacks from the CPG service"
---

<p>cpg_dispatch – Dispatches callbacks from the CPG service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
int cpg_dispatch(cpg_handle_t handle, cpg_dispatch_t *dispatch_types);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_dispatch</b> function is used to dispatch configuration changes or messages from the closed process groups API.</p>
<p>Each application may have several connections to the CPG API. Each application uses the <i>handle</i> argument to uniquely identify the connection.</p>
<p>The <i>dispatch_types</i> argument is used to identify the type of dispatch to execute. The possible types are defined by the structure:</p>
 <pre>typedef enum {
        CS_DISPATCH_ONE,
        CS_DISPATCH_ALL,
        CS_DISPATCH_BLOCKING
} cpg_dispatch_t;
</pre> <p>The dispatch values have the following meanings:</p>
<dl> 
<dt><b>CS_DISPATCH_ONE</b></dt> 
<dd>Dispatch atleast one callback, blocking until the callback is dispatched.</dd> 
<dt><b>CS_DISPATCH_ALL</b></dt> 
<dd>Dispatch all waiting callbacks without blocking to wait for any callbacks.</dd> 
<dt><b>CS_DISPATCH_BLOCKING</b></dt> 
<dd>Dispatch all callbacks, blocking indefinitely. This is used in a threaded program where a thread is created, and then cpg_dispatch() is called immediately from the created thread to execute callbacks.</dd> 
<dt><b>CS_DISPATCH_ONE_NONBLOCKING</b></dt> 
<dd>Dispatch at most one callback. If there is no pending callback, CS_ERR_TRY_AGAIN is returned.  </dd>
</dl> <h2>RETURN VALUE</h2>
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
