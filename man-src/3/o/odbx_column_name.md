---
title: "odbx_column_name(3)"
name: "odbx_column_name"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_column_name/"
description: "odbx_column_name – Get the name of a column in the current result set"
---

<p>odbx_column_name – Get the name of a column in the current result set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
char* odbx_column_name
(odbx_result_t* result, unsigned long pos);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_column_name</b>() gets the name of the column specified by pos in the current result set returned by <b>odbx_result</b>(). The column names will not change within the result set with the exception described for MySQL in <b>odbx_column_count</b>() when the first result set wasn't retrieved completely before <b>odbx_result</b>() was called again.</p>
<p>The result parameter required by this function must be a valid result set returned by <b>odbx_result</b>() and must not have been feed to <b>odbx_result_finish</b>() before.</p>
<p>Valid column indices for the requested column provided via pos start with zero and end with the value returned by <b>odbx_column_count</b>() minus one.</p> <h2>RETURN VALUE</h2>
<p>The return value of <b>odbx_column_name</b>() is a pointer to a zero terminated string which consists of the name of the requested column. This pointer is allocated by the database client library and must not be freed by the application. The content of the string may be overwritten by the next call to <b>odbx_column_name</b>()</p> <h2>ERRORS</h2>
<p>Errors can occur if the given result parameter is NULL or invalid or if the value of pos is out of range, i.e. more than <b>odbx_column_count</b>() minus one.</p> <h2>SEE ALSO</h2>
<p><b>odbx_column_count</b>(), <b>odbx_column_type</b>(), <b>odbx_result</b>()</p>
