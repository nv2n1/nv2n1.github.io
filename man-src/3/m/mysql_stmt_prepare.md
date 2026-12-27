---
title: "mysql_stmt_prepare(3)"
name: "mysql_stmt_prepare"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_prepare/"
description: "mysql_stmt_prepare – Prepares the SQL query."
---

<h3>Name</h3>
<p>mysql_stmt_prepare - Prepares an SQL string</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_stmt_prepare(MYSQL_STMT * stmt,
                       const char * query,
                       unsigned long length);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Prepares the SQL query.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>query - SQL statement</dd> 
<dt>•</dt> 
<dd>length - length of SQL statement</dd>
</dl> <h3>Return value</h3>
<p>Zero on success, non zero on error.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The parameter markers must be bound to application variables using <b>mysql_stmt_bind_param(3)</b>.</dd> 
<dt>•</dt> 
<dd>The maximum number of parameters is 65535 (0xFFFF).</dd> 
<dt>•</dt> 
<dd>The markers are legal only in certain places in SQL statements. For example, they are allowed in the VALUES() list ofINSERT statement (to specify column values for a row), or in a comparison with a column in a [select()](WHERE]] clause to specify a comparison value. However, they are not allowed in identifiers (such as table or column names) in the select list that names the columns to be returned by SELECT statement, or to specify both operands of a binary operator such as the equal sign. The latter restriction is necessary because it would be impossible to determine the parameter type. In general, parameters are legal only in Data Manipulation Language (DML) statements, and not in Data Definition Language (DDL) statements.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_init(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_param_count(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_execute(3)</b></dd>
</dl>
