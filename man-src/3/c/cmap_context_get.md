---

title: "cmap_context_get(3)"
name: "cmap_context_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_context_get/"
description: "cmap_context_get – Gets the context variable for a CMAP instance"
---

<p>cmap_context_get – Gets the context variable for a CMAP instance</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_context_get (cmap_handle_t handle, const void **context);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_context_get</b> function is used to retrieve the context variable previously stored using <b><a href="/docs/linux/man/3-cmap_context_set/">cmap_context_set</a>(3).</b></p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_context_set/">cmap_context_set</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
