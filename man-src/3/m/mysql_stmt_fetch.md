---
title: "mysql_stmt_fetch(3)"
name: "mysql_stmt_fetch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_fetch/"
description: "mysql_stmt_fetch – Fetch the result from a prepared statement into the buffer bound by [mysql_stmt_bind_result()}(mysql_stmt_bind_result)."
---

<h3>Name</h3>
<p>mysql_stmt_fetch - Fetches result set row from a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_stmt_fetch(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Fetch the result from a prepared statement into the buffer bound by [mysql_stmt_bind_result()}(mysql_stmt_bind_result).</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns 0 for success, MYSQL_NO_DATA if the end of the result set has been reached, or MYSQL_DATA_TRUNCATION if one or more values are truncated.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Note that all columns must be bound by the application before calling mysql_stmt_fetch().</dd> 
<dt>•</dt> 
<dd>Data are transferred unbuffered without calling <b>mysql_stmt_store_result(3)</b> which can decrease performance (but reduces memory cost).</dd> 
<dt>•</dt> 
<dd>Truncation reporting must be enabled by function <b>mysql_optionsv(3)</b> with option MYSQL_REPORT_DATA_TRUNCATION</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_prepare(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_bind_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_execute(3)</b></dd>
</dl>
