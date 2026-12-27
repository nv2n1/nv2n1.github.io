---
title: "mysql_stmt_next_result(3)"
name: "mysql_stmt_next_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_next_result/"
description: "mysql_stmt_next_result – Prepares next result set from a previous call to mysql_stmt_execute(3) which can be retrieved by mysql_stmt_store_result(3)."
---

<h3>Name</h3>
<p>mysql_stmt_next_result - prepares next result set of a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_stmt_next_result(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Prepares next result set from a previous call to <b>mysql_stmt_execute(3)</b> which can be retrieved by <b>mysql_stmt_store_result(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by [mysql_stmt_init()](mysql_stmt_init().]]</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, nonzero if an error occurred.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The function <b>mysql_stmt_more_results(3)</b> indicates if further result sets are available.</dd> 
<dt>•</dt> 
<dd>If the execution of a stored procedure produced multiple result sets the return value of <b>mysql_stmt_errno(3)</b>/error() might change and there will be no result set available.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_execute(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_more_results(3)</b></dd>
</dl>
