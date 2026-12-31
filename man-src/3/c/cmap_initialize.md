---

title: "cmap_initialize(3)"
name: "cmap_initialize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_initialize/"
description: "cmap_initialize – Initialize CMAP API"
---

<p>cmap_initialize – Initialize CMAP API</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_initialize (cmap_handle_t *handle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_initialize</b> function is used to initialize a connection to the Configuration Map API. Each application may have several connections to the CMAP API. Each application uses the <i>handle</i> argument to uniquely identify the connection. The <i>handle</i> argument is then used in other function calls to identify the connection to be used for communication with the CMAP service.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_finalize/">cmap_finalize</a></b>(3), <b>cmap_initialize_map</b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
