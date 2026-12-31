---
title: "sam_data_getsize(3)"
name: "sam_data_getsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_data_getsize/"
description: "sam_data_getsize – Return size of stored data in bytes"
---

<p>sam_data_getsize – Return size of stored data in bytes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_data_getsize (size_t *size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_data_getsize</b> function is used to return size of stored data. Size is returned in bytes. If user data is NULL, zero is returned. Function is intended to be used before <b><a href="/docs/linux/man/3-sam_data_restore/">sam_data_restore</a>(3)</b> call to properly allocate buffer for restored data.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>component was not initialized by calling <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a>(3)</b> or it was finalized.</dd> 
<dt>CS_ERR_INVALID_PARAM</dt> 
<dd>size parameter is NULL  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_data_store/">sam_data_store</a></b>(3), <b><a href="/docs/linux/man/3-sam_data_restore/">sam_data_restore</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
