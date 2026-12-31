---

title: "cmap_iter_init(3)"
name: "cmap_iter_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_iter_init/"
description: "cmap_iter_init – Initialize iterator for keys stored in CMAP"
---

<p>cmap_iter_init – Initialize iterator for keys stored in CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_iter_init (cmap_handle_t handle, const char *prefix, cmap_iter_handle_t *cmap_iter_handle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_iter_init</b> function is used to initialize iteration of all keys with given <i>prefix.</i> The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>prefix</i> is string, and every returned key must have name with given prefix. This variable can also be NULL (or empty string) and then all keys are iterated.</p>
<p><b>cmap_iter_init</b> is used only for initialize context for future <b><a href="/docs/linux/man/3-cmap_iter_next/">cmap_iter_next</a>(3)</b> calls and handle needed for that function is returned in <i>cmap_iter_handle</i> variable. When you have finished iteration over objects, call <b><a href="/docs/linux/man/3-cmap_iter_finalize/">cmap_iter_finalize</a>(3)</b> function to free up memory associated with iteration.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If there are no items with given prefixes, CS_ERR_NO_SECTIONS is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_iter_next/">cmap_iter_next</a></b>(3), <b><a href="/docs/linux/man/3-cmap_iter_finalize/">cmap_iter_finalize</a></b>(3), <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
