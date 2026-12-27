---
title: "mysql_fetch_fields(3)"
name: "mysql_fetch_fields"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_fetch_fields/"
description: "mysql_fetch_fields – This function serves an identical purpose to the mysql_fetch_field(3) function with the single difference that instead of returning one field at a time for each field, the..."
---

<h3>Name</h3>
<p>mysql_fetch_fields - returns an array of fields</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_FIELD * mysql_fetch_fields(MYSQL_RES * res);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>This function serves an identical purpose to the <b>mysql_fetch_field(3)</b> function with the single difference that instead of returning one field at a time for each field, the fields are returned as an array. Each field contains the definition for a column of the result set.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>res - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>The total number of fields can be obtained by <b>mysql_field_count(3)</b>.</p> <h3>Return value</h3>
<p>an array of type MYSQL_FIELD.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_fetch_field(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_fetch_field_direct(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_field_count(3)</b></dd>
</dl>
