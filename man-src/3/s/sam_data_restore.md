---
title: "sam_data_restore(3)"
name: "sam_data_restore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_data_restore/"
description: "sam_data_restore – Restore previously saved user data"
---

<p>sam_data_restore – Restore previously saved user data</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_data_restore (void *data, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_data_restore</b> function is used to restore data, previously saved by calling <b><a href="/docs/linux/man/3-sam_data_store/">sam_data_store</a>(3)</b>. Such data survives between instances.</p>

<p>The <i>data</i> parameter is pointer to memory initialized by caller. Stored data are copied there. This also means, that caller is responsible for freeing memory.</p>

<p>The <i>size</i> parameter is length of <i>data</i>. This one must be at least same length as previously stored data otherwise error is returned. Parameter can be larger but only stored data size bytes are changed.</p>
<p>Use <b><a href="/docs/linux/man/3-sam_data_getsize/">sam_data_getsize</a>(3)</b> to find out length of stored data.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>component was not initialized by calling <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a>(3)</b> or it was finalized.</dd> 
<dt>CS_ERR_INVALID_PARAM</dt> 
<dd>data parameter is NULL or size is less then currently stored data length  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_data_getsize/">sam_data_getsize</a></b>(3), <b><a href="/docs/linux/man/3-sam_data_store/">sam_data_store</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
