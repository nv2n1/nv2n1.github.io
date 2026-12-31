---

title: "cmap_delete(3)"
name: "cmap_delete"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_delete/"
description: "cmap_delete – Delete key/value pair from the CMAP service"
---

<p>cmap_delete – Delete key/value pair from the CMAP service</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_delete(cmap_handle_t handle, const char *key_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_delete</b> function is used to delete key from cmap. Key must be previously created by <b><a href="/docs/linux/man/3-cmap_set/">cmap_set</a>(3)</b> function. The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>key_name</i> is name of key to delete.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If key_name is unspecified, CS_ERR_INVALID_PARAM is returned. For nonexisting keys, CS_ERR_NOT_EXIST error is returned. Some of keys may be tagged read-only directly in corosync and deleting such key will result in CS_ERR_ACCESS error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cmap_set/">cmap_set</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
