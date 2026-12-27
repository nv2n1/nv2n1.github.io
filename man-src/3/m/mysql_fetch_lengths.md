---
title: "mysql_fetch_lengths(3)"
name: "mysql_fetch_lengths"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_fetch_lengths/"
description: "mysql_fetch_lengths – The mysql_fetch_lengths() function returns an array containing the lengths of every column of the current row within the result set (not including terminating zero character)..."
---

<h3>Name</h3>
<p>mysql_fetch_lengths - returns an array of length values for the current row</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned long * mysql_fetch_lengths(MYSQL_RES * result);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>The mysql_fetch_lengths() function returns an array containing the lengths of every column of the current row within the result set (not including terminating zero character) or NULL if an error occurred.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>. ### Notes mysql_fetch_lengths() is valid only for the current row of the result set. It returns NULL if you call it before calling <b>mysql_fetch_row(3)</b> or after retrieving all rows in the result.</dd>
</dl> <h3>Return value</h3>
<p>An array of unsigned long values . The size of the array can be determined by the number of fields in current result set.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_field_count(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_fetch_row(3)</b></dd>
</dl>
