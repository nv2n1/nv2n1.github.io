---
title: "mysql_fetch_row(3)"
name: "mysql_fetch_row"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_fetch_row/"
description: "mysql_fetch_row – Fetches one row of data from the result set and returns it as an array of char pointers (MYSQL_ROW), where each column is stored in an offset starting from 0 (zero)."
---

<h3>Name</h3>
<p>mysql_fetch_row - fetches row of data from result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_ROW mysql_fetch_row(MYSQL_RES * result);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Fetches one row of data from the result set and returns it as an array of char pointers (MYSQL_ROW), where each column is stored in an offset starting from 0 (zero). Each subsequent call to this function will return the next row within the result set, or NULL if there are no more rows.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>If a column contains a NULL value the corresponding char pointer will be set to NULL.</dd> 
<dt>•</dt> 
<dd>Memory associated to MYSQL_ROW will be freed when calling <b>mysql_free_result(3)</b> function.</dd>
</dl> <h3>Return value</h3>
<p>A MYSQL_ROW structure (array of character pointers) representing the data of the current row. If there are no more rows available NULLwill be returned.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd>
</dl>
