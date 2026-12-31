---

title: "cmap_track_delete(3)"
name: "cmap_track_delete"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_track_delete/"
description: "cmap_track_delete – Remove tracking of values in CMAP"
---

<p>cmap_track_delete – Remove tracking of values in CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_track_delete (cmap_handle_t handle, cmap_track_handle_t track_handle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_track_delte</b> function is used to remove tracking of values changed in CMAP. The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>track_handle</i> argument is iterator handle obtained by <b><a href="/docs/linux/man/3-cmap_track_add/">cmap_track_add</a>(3)</b> function.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. CS_ERR_BAD_HANDLE error is returned when track_handle is invalid.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_track_add/">cmap_track_add</a></b>(3), <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
