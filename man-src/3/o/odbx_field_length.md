---
title: "odbx_field_length(3)"
name: "odbx_field_length"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_field_length/"
description: "odbx_field_length – Returns the length of a field value"
---

<p>odbx_field_length – Returns the length of a field value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
unsigned long odbx_field_length
(odbx_result_t* result, unsigned long pos);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_field_length</b>() returns the length of the field value in bytes. The field is part of the current row which was retrieved by the latest call to <b>odbx_row_fetch</b>() and is specified by the column index given by pos.</p>
<p>The result parameter required by this function must be a valid result set returned by <b>odbx_result</b>() and must not has been feed to <b>odbx_result_finish</b>() before.</p>
<p>Valid column indices for the requested column provided via pos start with zero and end with the value returned by <b>odbx_column_count</b>() minus one.</p> <h2>RETURN VALUE</h2>
<p>The <b>odbx_field_length</b>() function provides the number of bytes of the specified field to the caller. If the field value consists of character data, the returned length will be without the terminating zero character. For binary values the exact size of the block as stored in the database is returned.</p> <h2>ERRORS</h2>
<p>This function will also return zero if the result parameter is invalid or if the value of pos is out of range.</p> <h2>SEE ALSO</h2>
<p><b>odbx_field_value</b>(), <b>odbx_result</b>()</p>
