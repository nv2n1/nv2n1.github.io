---

title: "cmap_iter_next(3)"
name: "cmap_iter_next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_iter_next/"
description: "cmap_iter_next – Return next item in iteration in CMAP"
---

<p>cmap_iter_next – Return next item in iteration in CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_iter_next(cmap_handle_t handle, cmap_iter_handle_t iter_handle, char key_name[], size_t *value_len, cmap_value_types_t *type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_iter_next</b> function is used to get next value in iteration. The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>iter_handle</i> argument is iterator handle obtained by <b><a href="/docs/linux/man/3-cmap_iter_init/">cmap_iter_init</a>(3)</b> function. Following key name is stored inside <i>key_name</i> argument, which must be preallocated by caller and its guaranteed maximum size is CMAP_KEYNAME_MAXLEN (currently 255). <i>value_len</i> is pointer where length of value is stored, but can be NULL. <i>type</i> is also optional argument (can be NULL) and here type of value is stored (type is one of types described in <b><a href="/docs/linux/man/3-cmap_get/">cmap_get</a>(3)</b> function).</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If there are no more items to iterate, CS_NO_SECTION error code is returned.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_iter_init/">cmap_iter_init</a></b>(3), <b><a href="/docs/linux/man/3-cmap_iter_finalize/">cmap_iter_finalize</a></b>(3), <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cmap_get/">cmap_get</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
