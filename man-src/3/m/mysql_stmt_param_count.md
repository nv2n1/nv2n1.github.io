---
title: "mysql_stmt_param_count(3)"
name: "mysql_stmt_param_count"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_param_count/"
description: "mysql_stmt_param_count – Returns the number of parameter markers present in the prepared statement."
---

<h3>Name</h3>
<p>mysql_stmt_param_count - Returns number of parameters</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned long mysql_stmt_param_count(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of parameter markers present in the prepared statement. Parameter markers are specified as ? (question mark)</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>The number of parameter markers in prepared statement.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>This function will not deliver a valid result until mysql_stmt_prepare()() was called.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_stmt_prepare()()</dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_field_count(3)</b></dd>
</dl>
