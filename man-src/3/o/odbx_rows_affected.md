---
title: "odbx_rows_affected(3)"
name: "odbx_rows_affected"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_rows_affected/"
description: "odbx_rows_affected – Returns the number of changed records"
---

<p>odbx_rows_affected – Returns the number of changed records</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
uint64_t odbx_rows_affected
(odbx_result_t* result);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the number of rows that have been changed by the current statement whose result set was retrieved by <b>odbx_result</b>(). Affected rows are only returned for DELETE, INSERT or UPDATE statements and their concrete number depends on the database implementation. Instead returning the number of rows which are matched by the WHERE clause, MySQL for example does only count the rows whose values have really been changed.</p>
<p>The result parameter required by this function must be a valid result set returned by <b>odbx_result</b>() and must not has been feed to <b>odbx_result_finish</b>() before.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_rows_affected</b>() returns the number of changed rows on success and zero if the database server didn't alter any rows. A value of zero can be returned if the statement doesn't match any rows. Some database server like MySQL may return a lower number than expected because they doesn't modify records whose values wouldn't change.</p> <h2>ERRORS</h2>
<p>This function will also return zero if the result parameter is invalid.</p> <h2>SEE ALSO</h2>
<p><b>odbx_result</b>(), <b>odbx_result_finish</b>()</p>
