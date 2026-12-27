---
title: "mysql_commit(3)"
name: "mysql_commit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_commit/"
description: "mysql_commit – Commits the current transaction for the specified database connection."
---

<h3>Name</h3>
<p>mysql_commit - Commits the current transaction</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_commit(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Commits the current transaction for the specified database connection. Returns zero on success, nonzero if an error occurred.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>Executing mysql_commit() will not affected the behaviour of autocommit. This means, any update or insert statements following mysql_commit() will be rolled back when the connection gets closed.</p>
<p>== See also * <b>mysql_autocommit(3)</b> * <b>mysql_rollback(3)</b></p>
