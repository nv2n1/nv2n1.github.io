---
title: "mysql_rollback(3)"
name: "mysql_rollback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_rollback/"
description: "mysql_rollback – Rolls back the current transaction for the database."
---

<h3>Name</h3>
<p>mysql_rollback - Rolls back the current transaction</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_rollback(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Rolls back the current transaction for the database. Returns zero on success, nonzero if an error occurred.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_rollback() will not work as expected if autocommit mode was set or the storage engine does not support transactions.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_commit(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_autocommit(3)</b></dd>
</dl>
