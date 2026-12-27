---
title: "mysql_stmt_bind_result(3)"
name: "mysql_stmt_bind_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_bind_result/"
description: "mysql_stmt_bind_result – Binds columns in the result set to variables."
---

<h3>Name</h3>
<p>mysql_stmt_bind_result - binds result columns to variables</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_bind_result(MYSQL_STMT * stmt,
                               MYSQL_BIND * bind);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Binds columns in the result set to variables. Returns zero on success, non-zero on failure.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>bind - an array of [MYSQL_BIND]] structures. The size of this array must be equal to the number of columns in result set.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To determine the number of columns in result set use <b>mysql_stmt_field_count(3)</b>.</dd> 
<dt>•</dt> 
<dd>A column can be bound or rebound at any time, even after a result set has been partially retrieved. The new binding takes effect the next time <b>mysql_stmt_fetch(3)</b> is called.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_field_count(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_execute(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_fetch(3)</b></dd>
</dl>
