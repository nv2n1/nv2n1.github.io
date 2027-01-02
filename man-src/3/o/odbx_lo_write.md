---
title: "odbx_lo_write(3)"
name: "odbx_lo_write"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_lo_write/"
description: "odbx_lo_write – Writes buffer content into the large object"
---

<p>odbx_lo_write – Writes buffer content into the large object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
ssize_t odbx_lo_write
(odbx_lo_t* lo, void* buffer, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_lo_write</b>() sends the data supplied in buffer to the server for storing it inside the large object. The function can be called more than once to add subsequent parts of the content to the object. If it isn't a new or empty object, the existing data will be overwritten and truncated to the new size. It's not possible to update only parts of the content as some databases doesn't support to position the internal file position indicator.</p>
<p>The lo parameter has to be the large object handle created and returned by <b>odbx_lo_open</b>() via its second parameter. It becomes invalid after it was supplied to <b>odbx_lo_close</b>() and this function will return an error in this case. The data which should be send to the server is read from buffer up to buflen bytes.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_lo_write</b>() returns the number of bytes read from buffer and sent to the database server, which may be up to buflen bytes. It isn't guaranteed that the complete chunk was sent to the server, so the returned size may be less than the value in buflen. On error, a code whose value is less than zero is returned if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library couldn't write to the large object successfully</dd> 
<dt>-ODBX_ERR_HANDLE</dt> 
<dd>lo is NULL or the supplied large object handle is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_lo_open</b>(), <b>odbx_lo_close</b>()</p>
