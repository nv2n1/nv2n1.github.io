---
title: "mysql_stmt_sqlstate(3)"
name: "mysql_stmt_sqlstate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_sqlstate/"
description: "mysql_stmt_sqlstate – Returns a string containing the SQLSTATE error code for the most recently invoked prepared statement function that can succeed or fail."
---

<h3>Name</h3>
<p>mysql_stmt_sqlstate - Returns SQLSTATE error from previous statement operation.</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_stmt_sqlstate(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns a string containing the SQLSTATE error code for the most recently invoked prepared statement function that can succeed or fail. ## Parameter * stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>. ## Return value Returns a 5 digit error code. `00000' means no error. The values are specified by ANSI SQL and ODBC.</p> <h3>Notes</h3>
<p>Please note that not all client library error codes are mapped to SQLSTATE errors. Errors which can’t be mapped will returned as value HY000.</p> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_errno(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_error(3)</b></dd>
</dl>
