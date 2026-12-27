---
title: "mysql_stmt_error(3)"
name: "mysql_stmt_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_error/"
description: "mysql_stmt_error – Returns a string containing the error message for the most recently invoked statement function that can succeed or fail."
---

<h3>Name</h3>
<p>mysql_stmt_error - Returns a string description for the last statement error</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_stmt_error(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns a string containing the error message for the most recently invoked statement function that can succeed or fail. The string will be empty if no error occurred.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<dl> 
<dt>•</dt> 
<dd>A string describing the last error or an empty string if no error occurred.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Client error messages are listed in the errmsg.h header file, server error messages are listed in the mysqld_error.h header file of the server source distribution.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_errno(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_sqlstate(3)</b></dd>
</dl>
