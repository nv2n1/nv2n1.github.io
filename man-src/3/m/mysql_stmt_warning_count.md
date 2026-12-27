---
title: "mysql_stmt_warning_count(3)"
name: "mysql_stmt_warning_count"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_warning_count/"
description: "mysql_stmt_warning_count – Returns the number of warnings from the last executed statement, or zero if there are no warnings."
---

<h3>Name</h3>
<p>mysql_stmt_warning_count - Returns the number of warnings from the last executed statement.</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_stmt_warning_count(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of warnings from the last executed statement, or zero if there are no warnings. ## Parameter * stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</p> <h3>Return value</h3>
<p>Returns the number of warnings.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>For retrieving warning messages you should use the SQL command SHOW WARNINGS.</dd> 
<dt>•</dt> 
<dd>If SQL_MODE TRADITIONAL is enabled an error instead of warning will be returned. For detailed information check the server documentation. ## History This function was added in Connector/C 3.0.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_warning_count(3)</b></dd>
</dl>
