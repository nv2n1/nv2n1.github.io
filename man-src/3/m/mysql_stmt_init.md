---
title: "mysql_stmt_init(3)"
name: "mysql_stmt_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_init/"
description: "mysql_stmt_init – Initializes and allocates memory for a prepared statement."
---

<h3>Name</h3>
<p>mysql_stmt_init - Initializes a prepared statement handle</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_STMT * mysql_stmt_init(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Initializes and allocates memory for a prepared statement.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns a pointer to a MYSQL_STMT structure or NULL if an error occurred.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Members of the MYSQL_STMT structure are not intended for application use.</dd> 
<dt>•</dt> 
<dd>A statement handle which was allocated by mysql_stmt_init() needs to be freed with <b>mysql_stmt_close(3)</b>.</dd> 
<dt>•</dt> 
<dd>Any subsequent calls to any mysql_stmt function will fail until <b>mysql_stmt_prepare(3)</b> was called.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_close(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_prepare(3)</b></dd>
</dl>
