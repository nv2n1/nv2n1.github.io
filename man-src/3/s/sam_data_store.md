---
title: "sam_data_store(3)"
name: "sam_data_store"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sam_data_store/"
description: "sam_data_store – Store user data"
---

<p>sam_data_store – Store user data</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/sam.h&gt;
cs_error_t sam_data_store (const void *data, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sam_data_store</b> function is used to store data, which survives between instances.</p>

<p>The <i>data</i> parameter is pointer to memory with data to store. Data are stored in newly allocated memory inside library, so caller can safely remove them after call of function.</p>
<p>You can use NULL as parameter to remove and free previously saved data. In this case <i>size</i> argument is ignored.</p>

<p>The <i>size</i> parameter is length of <i>data</i>.</p>
<p>Use <b><a href="/docs/linux/man/3-sam_data_getsize/">sam_data_getsize</a>(3)</b> to find out length of stored data and <b><a href="/docs/linux/man/3-sam_data_restore/">sam_data_restore</a>(3)</b> to restore stored data.</p>
 <h2>RETURN VALUE</h2>
<p>This call return CS_OK value if successful, otherwise and error is returned.</p>
 <h2>ERRORS</h2>
<dl> 
<dt>CS_ERR_BAD_HANDLE</dt> 
<dd>component was not initialized by calling <b><a href="/docs/linux/man/3-sam_initialize/">sam_initialize</a>(3)</b> or it was finalized.</dd> 
<dt>CS_ERR_NO_MEMORY</dt> 
<dd>internal malloc/realloc failed because data are too large</dd> 
<dt>CS_ERR_LIBRARY</dt> 
<dd>some internal error appeared (mostly because communication with parent process failed)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sam_data_getsize/">sam_data_getsize</a></b>(3), <b><a href="/docs/linux/man/3-sam_data_restore/">sam_data_restore</a></b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
