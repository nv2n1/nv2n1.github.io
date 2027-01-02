---
title: "odbx_lo_read(3)"
name: "odbx_lo_read"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_lo_read/"
description: "odbx_lo_read – Reads content from a large object"
---

<p>odbx_lo_read – Reads content from a large object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
ssize_t odbx_lo_read
(odbx_lo_t* lo, void* buffer, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p>To get the content of a large object, <b>odbx_lo_read</b>() fetches the data in one or more pieces from the server and stores it into the user supplied buffer. After opening the large object using <b>odbx_lo_open</b>(), the first call to <b>odbx_lo_read</b>() will return the bytes from the beginning. The second and all other calls will store subsequent parts of the large object content into the buffer until the end of the data is reached. To reread the content a second time, you have to close the large object handle and reopen it again as some databases provide no way to reposition the internal file position indicator for the stream.</p>
<p>The lo parameter has to be the large object handle created and returned by <b>odbx_lo_open</b>() via its second parameter. It becomes invalid after it was supplied to <b>odbx_lo_close</b>() and this function will return an error in this case. The large object content fetched from the server is stored into the user supplied buffer up to buflen bytes.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_lo_read</b>() returns the number of bytes placed into buffer, which may be up to buflen bytes. If the end of the content is reached and no more data is available, the return value will be 0. On error, a code whose value is less than zero is returned if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library couldn't read from the large object</dd> 
<dt>-ODBX_ERR_HANDLE</dt> 
<dd>lo is NULL or the supplied large object handle is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_lo_open</b>(), <b>odbx_lo_close</b>()</p>
