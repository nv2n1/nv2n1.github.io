---
title: "mysql_stmt_more_results(3)"
name: "mysql_stmt_more_results"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_more_results/"
description: "mysql_stmt_more_results – Indicates if one or more result sets are available from a previous call to mysql_stmt_execute(3)."
---

<h3>Name</h3>
<p>mysql_stmt_more_results - indicates if one or more results from a previously executed prepared statement are available</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_more_results(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Indicates if one or more result sets are available from a previous call to <b>mysql_stmt_execute(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by mysql_stmt_init() and executed by <b>mysql_stmt_execute(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Multiple result sets can be obtained by calling a stored procedure. Executing concatenated statements is not supported in prepared statement protocol.</dd>
</dl> <h3>Return value</h3>
<p>Returns 1 if more result sets are available, otherwise zero.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_next_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_store_result(3)</b></dd>
</dl>
