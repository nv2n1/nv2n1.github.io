---
title: "odbx_field_value(3)"
name: "odbx_field_value"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_field_value/"
description: "odbx_field_value – Returns the data stored in a field"
---

<p>odbx_field_value – Returns the data stored in a field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
const char* odbx_field_value
(odbx_result_t* result, unsigned long pos);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_field_value</b>() returns a pointer to the field data specified by the column index pos. The field is part of the current row which was retrieved by the latest call to <b>odbx_row_fetch</b>().</p>
<p>All values except binary objects are handed back as strings terminated by the zero character. This does also apply to numeric values, dates, etc. They have to be converted to their binary machine dependent representation before arithmetic operations can be done. If a value is undefined, i.e. &quot;NULL&quot; is attached to the field in the database, an equivalent NULL pointer is returned.</p>
<p>The result parameter required by this function must be a valid result set returned by <b>odbx_result</b>() and must not has been feed to <b>odbx_result_finish</b>() before.</p>
<p>Valid column indices for the requested column provided via pos start with zero and end with the value returned by <b>odbx_column_count</b>() minus one.</p> <h2>RETURN VALUE</h2>
<p>The function provides the address pointing to the beginning of the field value where the string or binary object is stored in memory to the caller. It returns a NULL pointer if the field is a &quot;NULL&quot; value.</p> <h2>ERRORS</h2>
<p>This function will also return zero if the result parameter is invalid or if the value of pos is out of range.</p> <h2>SEE ALSO</h2>
<p><b>odbx_column_type</b>(), <b>odbx_field_length</b>(), <b>odbx_result</b>()</p>
