---
title: "odbx_lo_close(3)"
name: "odbx_lo_close"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_lo_close/"
description: "odbx_lo_close – Closes a large object reference"
---

<p>odbx_lo_close – Closes a large object reference</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_lo_close
(odbx_lo_t* lo);</code></pre><h2>DESCRIPTION</h2>
<p>This function commits any changes made by <b>odbx_lo_write</b>() and closes the open large object handle. To ommit calling this function on open large object handles will result in memory leaks as the data structure and dependent memory aren't freed.</p>
<p>The lo parameter has to be the large object handle created and returned by <b>odbx_lo_open</b>() via its second parameter. It becomes invalid after it was supplied to <b>odbx_lo_close</b>() and this function will return an error in this case.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_lo_close</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library couldn't close the large object successfully</dd> 
<dt>-ODBX_ERR_HANDLE</dt> 
<dd>lo is NULL or the supplied large object handle is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_lo_open</b>()</p>
