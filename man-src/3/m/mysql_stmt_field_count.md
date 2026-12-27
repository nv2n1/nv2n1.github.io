---
title: "mysql_stmt_field_count(3)"
name: "mysql_stmt_field_count"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_field_count/"
description: "mysql_stmt_field_count – Returns the number of fields in a result set of a prepared statement."
---

<h3>Name</h3>
<p>mysql_stmt_field_count - Returns the number of fields in a result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_stmt_field_count(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of fields in a result set of a prepared statement.</p> <h3>Return value</h3>
<p>Number of fields or zero if the prepared statement has no result set.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The number of fields will be available after calling <b>mysql_stmt_prepare(3)</b></dd> 
<dt>•</dt> 
<dd>mysql_stmt_field_count() returns zero for statements which don’t produce a result set.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_prepare(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_param_count(3)</b></dd>
</dl>
