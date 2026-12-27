---
title: "mysql_stmt_affected_rows(3)"
name: "mysql_stmt_affected_rows"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_affected_rows/"
description: "mysql_stmt_affected_rows – Returns the number of affected rows by the last prepared statement associated with mysql, if the operation was an “upsert” (INSERT, UPDATE, DELETE or REPLACE) statement, or -1..."
---

<h3>Name</h3>
<p>mysql_stmt_affected_rows - Returns the number of affected rows from previous executed prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_ulonglong mysql_stmt_affected_rows(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of affected rows by the last prepared statement associated with mysql, if the operation was an “upsert” (INSERT, UPDATE, DELETE or REPLACE) statement, or -1 if the last prepared statement failed.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by [mysql_stmt_init()](mysql_stmt_init().]]</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>When using UPDATE, MariaDB will not update columns where the new value is the same as the old value. This creates the possibility that mysql_stmt_affected_rows() may not actually equal the number of rows matched, only the number of rows that were literally affected by the query.</dd> 
<dt>•</dt> 
<dd>The REPLACE statement first deletes the record with the same primary key and then inserts the new record. This function returns the number of deleted records in addition to the number of inserted records.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_insert_id(3)</b></dd>
</dl>
