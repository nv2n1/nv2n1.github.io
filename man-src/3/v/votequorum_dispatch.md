---
title: "votequorum_dispatch(3)"
name: "votequorum_dispatch"
section: "3"
letter: "v"
url: "/docs/linux/man/3-votequorum_dispatch/"
description: "votequorum_dispatch – Dispatches callbacks from the votequorum service"
---

<p>votequorum_dispatch – Dispatches callbacks from the votequorum service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/votequorum.h&gt;
int votequorum_dispatch(votequorum_handle_t handle, cs_dispatch_flags_t *dispatch_types);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>votequorum_dispatch</b> function is used to dispatch configuration changes.</p>
<p>Each application may have several connections to the votequorum API. Each application uses the <i>handle</i> argument to uniquely identify the connection.</p>
<p>The <i>dispatch_types</i> argument is used to identify the type of dispatch to execute. The possible types are defined by the structure:</p>

<pre>typedef enum {
        CS_DISPATCH_ONE = 1,
        CS_DISPATCH_ALL = 2,
        CS_DISPATCH_BLOCKING = 3,
        CS_DISPATCH_ONE_NONBLOCKING = 4
} cs_dispatch_flags_t;</pre>
<p>The dispatch values have the following meanings:</p>
<dl> 
<dt><b>CS_DISPATCH_ONE</b></dt> 
<dd>Dispatch at least one callback, blocking until the callback is dispatched.</dd> 
<dt><b>CS_DISPATCH_ALL</b></dt> 
<dd>Dispatch all waiting callbacks without blocking to wait for any callbacks.</dd> 
<dt><b>CS_DISPATCH_BLOCKING</b></dt> 
<dd>Dispatch all callbacks blocking indefinitely. This is used in a threaded program where a thread is created, and then quorum_dispatch() is called immediately from the created thread to execute callbacks.</dd> 
<dt><b>CS_DISPATCH_ONE_NONBLOCKING</b></dt> 
<dd>Dispatch at most one callback. If there is no pending callback, CS_ERR_TRY_AGAIN is returned.  </dd>
</dl> <h2>RETURN VALUE</h2>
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
<p><b>votequorum_overview</b>(3), <b><a href="/docs/linux/man/3-votequorum_initialize/">votequorum_initialize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_finalize/">votequorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_getinfo/">votequorum_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstart/">votequorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstop/">votequorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_fd_get/">votequorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_set/">votequorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_get/">votequorum_context_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_setexpected/">votequorum_setexpected</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_setvotes/">votequorum_setvotes</a></b>(3)</p>
