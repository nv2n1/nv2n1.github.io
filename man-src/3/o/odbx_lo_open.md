---
title: "odbx_lo_open(3)"
name: "odbx_lo_open"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_lo_open/"
description: "odbx_lo_open – Opens a large object in the database"
---

<p>odbx_lo_open – Opens a large object in the database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_lo_open
(odbx_result_t* result, odbx_lo_t** lo, const char* value);</code></pre><h2>DESCRIPTION</h2>
<p>Some database management systems store large amount of data in separate regions of the database and the content is only referenced by identifiers in the tables. The data types used for this are called Binary Large OBject (BLOB) and Character Large OBject (CLOB) and can be found in e.g. the Firebird and Oracle database servers. The OpenDBX library provides a large object interface to access, read and write their content via the &quot;odbx_lo_*()&quot; functions. To find out if large amount of data can be accessed directly or if the large object interface have to be used, <b>odbx_capabilities</b>() provides the answer when feed with the ODBX_CAP_LO</p>
<p>The result parameter has to be the result object created and returned by <b>odbx_result</b>(). It becomes invalid after it was supplied to <b>odbx_result_finish</b>() and this function will return an error in that case. The second parameter, the pointer to a odbx_lo_t*, will contain the newly created large object handle if <b>odbx_lo_open</b>() succeeds. The lo handle is necessary for all other functions of the large object interface so they are able to perform their operations on the referenced content. The last parameter must be the return value of <b>odbx_field_value</b>() but you have to check for NULL values before feeding the value to <b>odbx_lo_open</b>(). Otherwise, an error is returned.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_lo_open</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library couldn't open the large object</dd> 
<dt>-ODBX_ERR_NOMEM</dt> 
<dd>Allocating additionally required memory failed</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_capabilities</b>(), <b>odbx_field_value</b>(), <b>odbx_lo_close</b>(), <b>odbx_lo_read</b>(), <b>odbx_lo_write</b>(), <b>odbx_result</b>()</p>
