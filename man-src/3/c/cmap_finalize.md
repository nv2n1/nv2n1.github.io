---

title: "cmap_finalize(3)"
name: "cmap_finalize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_finalize/"
description: "cmap_finalize – Finalize connection to CMAP"
---

<p>cmap_finalize – Finalize connection to CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_finalize (cmap_handle_t handle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_finalize</b> function is used to to close a connection to the CMAP API. Once the connection is finalized, the handle may not be used again by applications. No more callbacks will be dispatched from the <b>cmap_dispatch</b> function.</p> <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned. CS_ERR_BAD_HANDLE error is returned when handle is invalid.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cmap_dispatch/">cmap_dispatch</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
