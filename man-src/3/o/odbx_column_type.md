---
title: "odbx_column_type(3)"
name: "odbx_column_type"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_column_type/"
description: "odbx_column_type – Returns the SQL data type of a column in the current result set"
---

<p>odbx_column_type – Returns the SQL data type of a column in the current result set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_column_type
(odbx_result_t* result, unsigned long pos);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_column_type</b>() returns the data type of the requested column within the current result set returned by <b>odbx_result</b>(). The column type applies to all fields at the same position of the rows fetched via <b>odbx_row_fetch</b>(). The definitions are based on the SQL2003 standard and the data types of the database server have to comply to the specification of the standard. Data types provided by database implementations which are not covered by the SQL2003 standard are subsumed as ODBX_TYPE_UNKNOWN.</p>
<p>The result parameter required by this function must be a valid result set returned by <b>odbx_result</b>() and must not has been feed to <b>odbx_result_finish</b>() before.</p>
<p>Valid column indices for the requested column provided via pos start with zero and end with the value returned by <b>odbx_column_count</b>() minus one.</p> <h2>RETURN VALUE</h2>
<p>If a values less than zero is returned, an error occurred. Possible error codes are listed in the error section and the application can retrieve a textual message of the error by calling <b>odbx_error</b>().</p>
<p>A positive return value including zero indicates one of the SQL2003 compliant data types listed below. Before release 1.1.5 of the OpenDBX library, types were defined as ODBX_* instead of ODBX_TYPE_*. The old definitions are kept for backward compatibility but shouldn't be used any more. They will be removed at some point in the future.</p>
<p>Exact numeric values:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_BOOLEAN: True/false values</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_SMALLINT: Signed 16 bit integer</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_INTEGER: Signed 32 bit integer</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_BIGINT: Signed 64 bit integer</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_DECIMAL: Exact signed numeric values with user defined precision</dd>
</dl>
<p>Approximate numeric values:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_REAL: Approximate numeric values (signed) with 32 bit precision</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_DOUBLE: Approximate numeric values (signed) with 64 bit precision</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_FLOAT: Approximate numeric values (signed) with user defined precision</dd>
</dl>
<p>String values:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_CHAR: Fixed number of characters</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_NCHAR: Fixed number of characters using a national character set</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_VARCHAR: Variable number of characters</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_NVARCHAR: Variable number of characters using a national character set</dd>
</dl>
<p>Large objects:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_CLOB: Large text object</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_NCLOB: Large text object using a national character set</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_XML: XML tree in text format</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_BLOB: Large binary object</dd>
</dl>
<p>Date and time values:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_TIME: Time including hours, minutes and seconds</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_TIME_TZ: Time with timezone information</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_TIMESTAMP: Date and time</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_TIMESTAMP_TZ: Date and time with timezone information</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_DATE: Date including year, month and day</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_INTERVAL: Date interval</dd>
</dl>
<p>Arrays and sets:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_ARRAY: Array of values</dd> 
<dt>•</dt> 
<dd>ODBX_TYPE_MULTISET: Associative arrays</dd>
</dl>
<p>External links:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_DATALINK: URI locators like URL links</dd>
</dl>
<p>Vendor specific:</p>
<dl> 
<dt>•</dt> 
<dd>ODBX_TYPE_UNKNOWN: Vendor specific data type without representation in SQL2003</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library returned an error</dd> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>Either the result parameter is NULL respectively is invalid or the value of pos is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_column_count</b>(), <b>odbx_column_name</b>(), <b>odbx_field_value</b>(), <b>odbx_result</b>()</p>
