---
title: "odbx_column_count(3)"
name: "odbx_column_count"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_column_count/"
description: "odbx_column_count – Get the number of columns in the current result set"
---

<p>odbx_column_count – Get the number of columns in the current result set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_column_count
(odbx_result_t* result);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the number of columns which belongs to the current result set allocated by <b>odbx_result</b>(). The number will never change within a result set with one notable exception: MySQL returns all outstanding rows of a previous result set first if they were not fetched completely by <b>odbx_row_fetch</b>() before. Therefore, the column count might change in this special situation. It is strongly advised to fetch all rows of a result set before calling <b>odbx_result</b>() again because other backends will return an error in this case.</p>
<p>The result parameter required by this function must be a valid result set returned by <b>odbx_result</b>() and must not has been feed to <b>odbx_result_finish</b>() before.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_column_count</b>() returns the number of columns/fields which are available in the current result set. The value depends on the column list being part of the SELECT query and it is zero if the query wasn't a SELECT-like query.</p> <h2>ERRORS</h2>
<p>This function will also return zero if the result parameter is invalid.</p> <h2>SEE ALSO</h2>
<p><b>odbx_column_name</b>(), <b>odbx_column_type</b>(), <b>odbx_result</b>()</p>
