---
title: "mysql_stmt_execute(3)"
name: "mysql_stmt_execute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_execute/"
description: "mysql_stmt_execute – Executes a prepared statement which was previously prepared by mysql_stmt_prepare(3)."
---

<h3>Name</h3>
<p>mysql_stmt_execute - Executes a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_stmt_execute(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Executes a prepared statement which was previously prepared by <b>mysql_stmt_prepare(3)</b>. When executed any parameter markers which exist will automatically be replaced with the appropriate data.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - A statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non-zero on failure.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>If the statement is UPDATE, REPLACE, DELETE or INSERT, the total number of affected rows can be determined by using the <b>mysql_stmt_affected_rows(3)</b> function. Likewise, if the query yields a result set the <b>mysql_stmt_fetch(3)</b> function is used.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_stmt_execute_direct(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_prepare(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_bind_param(3)</b></dd>
</dl>
