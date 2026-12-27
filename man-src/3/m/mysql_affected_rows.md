---
title: "mysql_affected_rows(3)"
name: "mysql_affected_rows"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_affected_rows/"
description: "mysql_affected_rows – Returns the number of affected rows by the last operation associated with mysql, if the operation was an “upsert” (INSERT, UPDATE, DELETE or REPLACE) statement, or -1 if the..."
---

<h3>Name</h3>
<p>mysql_affected_rows - returns the number of rows affected by the last operation</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_ulonglong mysql_affected_rows(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of affected rows by the last operation associated with mysql, if the operation was an “upsert” (INSERT, UPDATE, DELETE or REPLACE) statement, or -1 if the last operation failed.</p> <h3>Parameters:</h3>
<p>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</p> <h3>Notes:</h3>
<dl> 
<dt>•</dt> 
<dd>When using UPDATE, MariaDB will not update columns where the new value is the same as the old value. This creates the possibility that mysql_affected_rows may not actually equal the number of rows matched, only the number of rows that were literally affected by the query.</dd> 
<dt>•</dt> 
<dd>The REPLACE statement first deletes the record with the same primary key and then inserts the new record. This function returns the number of deleted records in addition to the number of inserted records.</dd>
</dl> <h2>Return value</h2>
<p>Returns the number of affected rows or -1 on error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_num_rows(3)</b></dd>
</dl>
