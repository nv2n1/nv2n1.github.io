---

title: "cpg_iteration_finalize(3)"
name: "cpg_iteration_finalize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_iteration_finalize/"
description: "cpg_iteration_finalize – Finalize iterator for members of CPG"
---

<p>cpg_iteration_finalize – Finalize iterator for members of CPG</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cpg.h&gt;
cs_error_t cpg_iteration_finalize (cpg_iteration_handle_t handle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cpg_iteration_finalize</b> function is used to free up memory associated with iteration obtained by calling of <b><a href="/docs/linux/man/3-cpg_iteration_initialize/">cpg_iteration_initialize</a>(3)</b> function. The <i>handle</i> argument is iterator handle obtained by <b><a href="/docs/linux/man/3-cpg_iteration_initialize/">cpg_iteration_initialize</a>(3)</b> function.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. CS_ERR_BAD_HANDLE error is returned when handle is invalid.</p>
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
