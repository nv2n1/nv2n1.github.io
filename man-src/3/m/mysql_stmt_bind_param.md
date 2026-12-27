---
title: "mysql_stmt_bind_param(3)"
name: "mysql_stmt_bind_param"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_bind_param/"
description: "mysql_stmt_bind_param – Binds variables for parameter markers in the prepared statement that was passed to mysql_stmt_prepare(3)."
---

<h3>Name</h3>
<p>mysql_stmt_bind_param - Binds parameter to a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_bind_param(MYSQL_STMT * stmt,
                              MYSQL_BIND * bind);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Binds variables for parameter markers in the prepared statement that was passed to <b>mysql_stmt_prepare(3)</b>. Returns zero on success, non-zero on failure.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>bind - an array of MYSQL_BIND structures. The size of this array must be equal to the number of parameters.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The number of parameters can be obtained by <b>mysql_stmt_param_count(3)</b>.</dd> 
<dt>•</dt> 
<dd>If the number of parameters is unknown, for example when using <b>mariadb_stmt_execute_direct(3)</b>, the number of parameters have to be specified with the <b>mysql_stmt_attr_set(3)</b> function.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_stmt_execute_direct(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_prepare(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_bind_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_execute(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_param_count(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_send_long_data(3)</b></dd>
</dl>
