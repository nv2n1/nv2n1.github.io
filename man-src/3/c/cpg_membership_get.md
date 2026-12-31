---

title: "cpg_membership_get(3)"
name: "cpg_membership_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_membership_get/"
description: "cpg_membership_get – Returns a list of members of a CPG group"
---

<p>cpg_membership_get – Returns a list of members of a CPG group</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
int cpg_membership_get(cpg_handle_t handle, struct cpg_name *groupName, struct cpg_address *member_list, int *member_list_entries);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_membership_get</b> function is used to determine the current processes in the configuration. You probably will not need to call this function much as one of the first confchg callbacks you will get will be from the cpg_join() function containing your process. The argument <i>handle</i> is used to reference the cpg instantiation. The argument <i>groupName</i> will return the name of the group The argument <i>member_list</i> will return the list of processors in the current membership. The argument <i>member_list_entries</i> should be set with the size of member_list and will return the size of the member_list after return from the function.</p> <h2>ERRORS</h2>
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
