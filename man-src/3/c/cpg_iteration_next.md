---

title: "cpg_iteration_next(3)"
name: "cpg_iteration_next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_iteration_next/"
description: "cpg_iteration_next – Return next item in iteration of CPG"
---

<p>cpg_iteration_next – Return next item in iteration of CPG</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
cs_error_t cpg_iteration_next (cpg_iteration_handle_t handle, struct cpg_iteration_description_t *description);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_iter_next</b> function is used to get next value in iteration. The <i>handle</i> argument is iterator handle obtained by <b>cpg_iteration_initalize(3)</b> function. <i>description</i> is pointer to structure with following definition:</p> <pre>struct cpg_iteration_description_t {
    struct cpg_name group;
    uint32_t nodeid;
    uint32_t pid;
};
</pre> <p>where <b>group</b> is name of group, <b>nodeid</b> is ID of connected node and <b>pid</b> is pid of connected process. If iteration was initialized with <b>CPG_ITERATION_NAME_ONLY</b> iteration type, both <b>nodeid</b> and <b>pid</b> are 0.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If there are no more items to iterate, CS_NO_SECTION error code is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cpg_iteration_initialize/">cpg_iteration_initialize</a></b>(3), <b>cpg_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
