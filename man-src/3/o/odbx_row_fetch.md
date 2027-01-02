---
title: "odbx_row_fetch(3)"
name: "odbx_row_fetch"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_row_fetch/"
description: "odbx_row_fetch – Retrieve rows from the result set"
---

<p>odbx_row_fetch – Retrieve rows from the result set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_row_fetch
(odbx_result_t* result);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the values of a row from the current result set returned by <b>odbx_result</b>(). Until this function is invoked, no row and field data is available via <b>odbx_field_length</b>() or <b>odbx_field_value</b>() and these functions will return zero respectively NULL.</p>
<p>Moreover, it is necessary to fetch all rows from a result set until zero is returned indicating that no more rows are available. Otherwise - depending on the backend - an error may occur after calling <b>odbx_result</b>() the next time or the outstanding rows will be returned within the next result.</p>
<p><b>odbx_row_fetch</b>() requires a valid result object which was created by <b>odbx_result</b>(). It must not have been feed to <b>odbx_result_finish</b>() before.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_row_fetch</b>() will return ODBX_ROW_NEXT (&quot;1&quot;) as long as rows are available from the result set. After the last row has been made available, further calls to this function will return ODBX_ROW_DONE (&quot;0&quot;) indicating that the result set doesn't contain more rows. The named constants are available since OpenDBX 1.3.2 and the numbers in brackets have to be used instead if a previous release is is the basis for the application development.</p>
<p>In case of an error, values less than zero are returned encodeing the reason why the error occurred.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>The result parameter is either NULL or the object is invalid. This is usually the case if result has been already feed to <b>odbx_result_finish</b>().</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_column_count</b>(), <b>odbx_column_name</b>(), <b>odbx_column_type</b>(), <b>odbx_error</b>(), <b>odbx_error_type</b>(), <b>odbx_field_length</b>(), <b>odbx_field_value</b>(), <b>odbx_result</b>()</p>
