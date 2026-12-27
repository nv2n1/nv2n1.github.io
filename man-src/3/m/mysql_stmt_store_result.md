---
title: "mysql_stmt_store_result(3)"
name: "mysql_stmt_store_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_store_result/"
description: "mysql_stmt_store_result – You must call mysql_stmt_store_result() for every query that successfully produces a result set only if you want to buffer the complete result set by the client, so that the..."
---

<h3>Name</h3>
<p>mysql_stmt_store_result - Transfers a result set from a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_stmt_store_result(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>You must call mysql_stmt_store_result() for every query that successfully produces a result set only if you want to buffer the complete result set by the client, so that the subsequent <b>mysql_stmt_fetch(3)</b> call returns buffered data.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, nonzero if an error occurred. ## Notes * You can detect whether the statement produced a result set by checking the return value of <b>mysql_stmt_field_count(3)</b> function.</p> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_field_count(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_fetch(3)</b></dd>
</dl>
