---

title: "cpg_context_set(3)"
name: "cpg_context_set"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_context_set/"
description: "cpg_context_set – Sets the context variable for a CPG instance"
---

<p>cpg_context_set – Sets the context variable for a CPG instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
int cpg_context_set(cpg_handle_t handle, void *context);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_context_set</b> function is used to set the context variable for a cpg instance. It has no meaning inside libcpg itself and will not be touched by the library. It can be retrieved using <b><a href="/docs/linux/man/3-cpg_context_get/">cpg_context_get</a>(3)</b></p> <h2>RETURN VALUE</h2>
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
