---
title: "mysql_stmt_num_rows(3)"
name: "mysql_stmt_num_rows"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_num_rows/"
description: "mysql_stmt_num_rows – Returns the number of rows in the result set."
---

<h3>Name</h3>
<p>mysql_stmt_num_rows - Returns number of rows in a prepared statement result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned long long mysql_stmt_num_rows(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of rows in the result set. The use of mysql_stmt_num_rows() depends on whether or not you used <b>mysql_stmt_store_result(3)</b> to buffer the entire result set in the statement handle.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Number of rows in the result set</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>If you use <b>mysql_stmt_store_result(3)</b>, mysql_stmt_num_rows() may be called immediately.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_store_result(3)</b></dd>
</dl>
