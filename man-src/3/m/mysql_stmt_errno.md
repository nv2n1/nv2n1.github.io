---
title: "mysql_stmt_errno(3)"
name: "mysql_stmt_errno"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_errno/"
description: "mysql_stmt_errno – Returns the error code for the most recently invoked statement function that can succeed or fail."
---

<h3>Name</h3>
<p>mysql_stmt_errno - Returns error code for the last statement error</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_stmt_errno(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the error code for the most recently invoked statement function that can succeed or fail.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns error code. A zero value means that no error occurred.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Client error messages are listed in errmsg.h header file, server error messages are listed in mysqld_error.h header file of the server source distribution.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_error(3)</b>,</dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_sqlstate(3)</b></dd>
</dl>
