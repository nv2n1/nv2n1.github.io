---
title: "odbx_result(3)"
name: "odbx_result"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_result/"
description: "odbx_result – Retrieves a result set from the database server"
---

<p>odbx_result – Retrieves a result set from the database server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_result
(odbx_t* handle, odbx_result_t** result, struct timeval* timeout, unsigned long chunk);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the result of a query statement sent by <b>odbx_query</b>() from the database server. After a statement was successfully executed, a dynamically allocated object representing the result set is stored in result which must be freed afterwards by <b>odbx_result_finish</b>(). Result sets for SELECT-like statements returned successfully by this function can be processed by calling <b>odbx_row_fetch</b>() until all rows are retrieved. If the statement was an INSERT, UPDATE, DELETE or a similar statement, the number of affected rows is available via <b>odbx_rows_affected</b>().</p>
<p>If a timeout or error occurs, the result pointer is set to NULL. In case of a timeout, <b>odbx_result</b>() should be called again because the query isn't canceled. This function must be called multiple times until it returns zero, even if the query contains only one statement. Otherwise, memory will be leaked and <b>odbx_query</b>() will return an error.</p>
<p>The third parameter (timeout) restricts the time the function is waiting for a result form the server. It may be NULL to wait until a result arrives. Otherwise, it can contain any number of seconds and microseconds in a timeval structure to wait for. The timeval structure must be set each time before calling <b>odbx_result</b>() because its content may get changed by the function. If the server doesn't respond within the timeout, the query isn't canceled! Instead, the next call to this function will wait for the same result set. Waiting the specified time may be implemented in the backends if it is possible, but there is no guarantee. If not, <b>odbx_result</b>() will return not before a responds arrives.</p>
<p>Dependent on the native database library, it may be possible to retrieve all rows at once (if chunk is zero), one by one or more than one row at once. All positive values including zero are allowed as values for chunk If paging (more than one row at once) is not supported by the backend, it will use &quot;one by one&quot; or &quot;all at once&quot; if this is the only option provided.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_result</b>() returns ODBX_RES_ROWS (&quot;3&quot;) if a result set is available and zero if no more results will be returned for the last query string sent via <b>odbx_query</b>() successfully. ODBX_RES_NOROWS (&quot;2&quot;) is returned if the statement was executed successfully but will not return a results set (like for INSERT, UPDATE and DELETE statements) and ODBX_RES_TIMEOUT (&quot;1&quot;) indicates a timeout. As soon as ODBX_RES_DONE (&quot;0&quot;) is returned, the available result sets were processed. The named constants are available since OpenDBX 1.3.2 and the numbers in brackets have to be used instead if a previous release is is the basis for the application development.</p>
<p>It returns an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details. In this case, the backends are responsible for freeing the data structures they allocated inside the function and to clear the errornous result set if there's one available. The backends will also set the given result pointer to NULL before returning the error. Nevertheless, if a non-fatal error occurred it's possible to retrieve further result sets and this is necessary before calling <b>odbx_query</b>() on the same connection again.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library returned an error</dd> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>Either handle or result are NULL or handle is invalid</dd> 
<dt>-ODBX_ERR_NOMEM</dt> 
<dd>Allocating the required memory for the result failed</dd> 
<dt>-ODBX_ERR_RESULT</dt> 
<dd>Waiting for a response from the server failed because the connection was lost</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_column_count</b>(), <b>odbx_column_name</b>(), <b>odbx_column_type</b>(), <b>odbx_rows_affected</b>(), <b>odbx_row_fetch</b>(), <b>odbx_result_finish</b>()</p>
