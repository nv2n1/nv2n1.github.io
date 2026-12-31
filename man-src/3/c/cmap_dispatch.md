---

title: "cmap_dispatch(3)"
name: "cmap_dispatch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_dispatch/"
description: "cmap_dispatch – Dispatches callbacks from the CMAP service"
---

<p>cmap_dispatch – Dispatches callbacks from the CMAP service</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_dispatch (cmap_handle_t handle, cs_dispatch_flags_t dispatch_types);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_dispatch</b> function is used to dispatch configuration changes.</p>
<p>Each application may have several connections to the CMAP API. Each application uses the <i>handle</i> argument to uniquely identify the connection.</p>
<p>The <i>dispatch_types</i> argument is used to identify the type of dispatch to execute. The possible types are CS_DISPATCH_ONE, CS_DISPATCH_ALL and CS_DISPATCH_BLOCKING.</p>
<p>The dispatch values have the following meanings:</p>
<dl> 
<dt><b>CS_DISPATCH_ONE</b></dt> 
<dd>Dispatch at least one callback, blocking until the callback is dispatched.</dd> 
<dt><b>CS_DISPATCH_ALL</b></dt> 
<dd>Dispatch all waiting callbacks without blocking to wait for any callbacks.</dd> 
<dt><b>CS_DISPATCH_BLOCKING</b></dt> 
<dd>Dispatch all callbacks blocking indefinitely. This is used in a threaded program where a thread is created, and then cs_dispatch() is called immediately from the created thread to execute callbacks.</dd> 
<dt><b>CS_DISPATCH_ONE_NONBLOCKING</b></dt> 
<dd>Dispatch at most one callback. If there is no pending callback, CS_ERR_TRY_AGAIN is returned.</dd>
</dl>
<p>It's needed to call <b><a href="/docs/linux/man/3-cmap_track_add/">cmap_track_add</a>(3)</b> to add tracked items and receive callbacks.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_track_add/">cmap_track_add</a></b>(3), <b><a href="/docs/linux/man/3-cmap_track_delete/">cmap_track_delete</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
