---

title: "cpg_iteration_initialize(3)"
name: "cpg_iteration_initialize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_iteration_initialize/"
description: "cpg_iteration_initialize – Initialize iterator for members of CPG"
---

<p>cpg_iteration_initialize – Initialize iterator for members of CPG</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
cs_error_t cpg_iteration_initialize (cpg_handle_t handle, cpg_iteration_type_t iteration_type, const struct cpg_name *group, cpg_iteration_handle_t *cpg_iteration_handle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_iteration_initialize</b> function is used to initialize iteration of CPG members. The <i>handle</i> argument is connection to CPG database obtained by calling <b><a href="/docs/linux/man/3-cpg_initialize/">cpg_initialize</a>(3)</b> function. <i>iteration_type</i> is used for limit number of returned items and can be one of:</p>
<p><b>CPG_ITERATION_NAME_ONLY</b> - only name of used groups are returned</p>
<p><b>CPG_ITERATION_ONE_GROUP</b> - only members group with name <i>group</i> are returned</p>
<p><b>CPG_ITERATION_ALL</b> - all members are returned</p>
<p>The <i>group</i> parameter is used only with <b>CPG_ITERATION_ONE_GROUP</b> and it's name of group with members to iterate. For other <i>iteration_type</i>, this parameter must be NULL.</p>
<p><b>cpg_iteration_initialize</b> is used only for initialize context for future <b><a href="/docs/linux/man/3-cpg_iteration_next/">cpg_iteration_next</a>(3)</b> calls and handle needed for that function is returned in <i>cpg_iteration_handle</i> variable. When you have finished iteration over objects, call <b><a href="/docs/linux/man/3-cpg_iteration_finalize/">cpg_iteration_finalize</a>(3)</b> function to free up memory associated with iteration.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If <i>cpg_iteration_handle</i> is NULL, <b>CS_ERR_INVALID_PARAM</b> error is returned. Same error is returned when <i>iteration_type</i> is <b>CPG_ITERATION_ONE_GROUP</b>, but <i>group</i> is NULL, or when <i>group</i> is not NULL and <i>iteration_type</i> is not <b>CPG_ITERATION_ONE_GROUP</b>. If there is not enough memory for internal store of data, <b>CS_ERR_NO_MEMORY</b> is returned. <b>CS_ERR_BAD_HANDLE</b> can be returned, if <i>handle</i> is not valid handle.</p>
 <h2>COMMON IPC ERRORS</h2>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cpg_iteration_next/">cpg_iteration_next</a></b>(3), <b><a href="/docs/linux/man/3-cpg_iteration_finalize/">cpg_iteration_finalize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_initialize/">cpg_initialize</a></b>(3), <b>cpg_overview</b>(3)</p>
